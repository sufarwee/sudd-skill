# Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com
import json
import os
import subprocess
import sys
import tempfile
import unittest

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MCP_SERVER = os.path.join(REPO_ROOT, "skills", "sudd", "scripts", "mcp_server.py")


class McpServerTest(unittest.TestCase):
    def _run_session(self, lines, home_dir):
        env = os.environ.copy()
        env["HOME"] = home_dir
        env["USERPROFILE"] = home_dir
        env["NO_COLOR"] = "1"
        payload = "\n".join(lines) + "\n"
        proc = subprocess.run(
            [sys.executable, MCP_SERVER],
            input=payload,
            text=True,
            encoding="utf-8",
            capture_output=True,
            env=env,
            timeout=30,
        )
        self.assertEqual(proc.returncode, 0, f"stderr: {proc.stderr}")
        responses = []
        for out_line in proc.stdout.splitlines():
            out_line = out_line.strip()
            if out_line:
                responses.append(json.loads(out_line))
        return responses

    def test_initialize_ping_and_tools_list(self):
        with tempfile.TemporaryDirectory() as tmp:
            reqs = [
                json.dumps({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2024-11-05"}}),
                json.dumps({"jsonrpc": "2.0", "method": "notifications/initialized"}),
                json.dumps({"jsonrpc": "2.0", "id": 2, "method": "ping"}),
                json.dumps({"jsonrpc": "2.0", "id": 3, "method": "tools/list"}),
            ]
            res = self._run_session(reqs, tmp)
            # Notification should not produce a response.
            self.assertEqual(len(res), 3)
            self.assertEqual(res[0]["id"], 1)
            self.assertEqual(res[0]["result"]["protocolVersion"], "2024-11-05")
            self.assertEqual(res[0]["result"]["serverInfo"]["name"], "sudd-mcp")
            self.assertEqual(res[1]["id"], 2)
            self.assertEqual(res[1]["result"], {})
            tools = res[2]["result"]["tools"]
            names = [t["name"] for t in tools]
            self.assertEqual(
                names,
                ["sudd_distill", "sudd_translate_out", "sudd_status", "sudd_chore", "sudd_config"],
            )
            for t in tools:
                self.assertIn("inputSchema", t)
                self.assertEqual(t["inputSchema"]["type"], "object")

    def test_tools_call_status_distill_chore_and_config(self):
        with tempfile.TemporaryDirectory() as tmp:
            sample_dir = os.path.join(tmp, "proj")
            os.makedirs(sample_dir)
            with open(os.path.join(sample_dir, "hello.txt"), "w", encoding="utf-8") as f:
                f.write("hello world\n")

            reqs = [
                json.dumps({
                    "jsonrpc": "2.0", "id": 1, "method": "tools/call",
                    "params": {"name": "sudd_status", "arguments": {"screen": "statusline"}},
                }),
                json.dumps({
                    "jsonrpc": "2.0", "id": 2, "method": "tools/call",
                    "params": {"name": "sudd_status", "arguments": {"screen": "usage"}},
                }),
                json.dumps({
                    "jsonrpc": "2.0", "id": 3, "method": "tools/call",
                    "params": {"name": "sudd_distill", "arguments": {"prompt": "ช่วยแก้บั๊กหน้า login ให้หน่อย", "dry_run": True}},
                }),
                json.dumps({
                    "jsonrpc": "2.0", "id": 4, "method": "tools/call",
                    "params": {"name": "sudd_chore", "arguments": {"query": "list files in folder", "cwd": sample_dir}},
                }),
                json.dumps({
                    "jsonrpc": "2.0", "id": 5, "method": "tools/call",
                    "params": {"name": "sudd_config", "arguments": {"level": "L2"}},
                }),
            ]
            res = self._run_session(reqs, tmp)
            self.assertEqual(len(res), 5)

            # statusline
            self.assertFalse(res[0]["result"]["isError"])
            self.assertIn("sudd", res[0]["result"]["content"][0]["text"])

            # usage
            self.assertFalse(res[1]["result"]["isError"])
            self.assertTrue(res[1]["result"]["content"][0]["text"])

            # distill dry-run
            self.assertFalse(res[2]["result"]["isError"])
            self.assertTrue(res[2]["result"]["content"][0]["text"])

            # chore
            self.assertFalse(res[3]["result"]["isError"])
            self.assertIn("hello.txt", res[3]["result"]["content"][0]["text"])

            # config update persisted
            self.assertFalse(res[4]["result"]["isError"])
            self.assertIn("level=L2", res[4]["result"]["content"][0]["text"])
            cfg_path = os.path.join(tmp, ".sudd", "config.json")
            self.assertTrue(os.path.isfile(cfg_path))
            with open(cfg_path, "r", encoding="utf-8") as f:
                saved = json.load(f)
            self.assertEqual(saved["level"], "L2")

    def test_invalid_json_and_unknown_tool_keep_server_alive(self):
        with tempfile.TemporaryDirectory() as tmp:
            reqs = [
                "{not valid json",
                json.dumps({
                    "jsonrpc": "2.0", "id": 1, "method": "tools/call",
                    "params": {"name": "no_such_tool", "arguments": {}},
                }),
                json.dumps({
                    "jsonrpc": "2.0", "id": 2, "method": "tools/call",
                    "params": {"name": "sudd_distill", "arguments": {}},
                }),
                json.dumps({"jsonrpc": "2.0", "id": 3, "method": "ping"}),
            ]
            res = self._run_session(reqs, tmp)
            self.assertEqual(len(res), 4)
            self.assertEqual(res[0]["error"]["code"], -32700)
            self.assertEqual(res[1]["id"], 1)
            self.assertEqual(res[1]["error"]["code"], -32601)
            self.assertEqual(res[2]["id"], 2)
            self.assertEqual(res[2]["error"]["code"], -32602)
            self.assertEqual(res[3]["id"], 3)
            self.assertEqual(res[3]["result"], {})

    def test_print_config_flag(self):
        proc = subprocess.run(
            [sys.executable, MCP_SERVER, "--print-config"],
            text=True,
            encoding="utf-8",
            capture_output=True,
            timeout=10,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("mcpServers", proc.stdout)
        self.assertIn("mcp_server.py", proc.stdout)
        self.assertIn("sudd-skill", proc.stdout)

    def test_install_and_uninstall_mcp_node(self):
        install_js = os.path.join(REPO_ROOT, "bin", "install.js")
        with tempfile.TemporaryDirectory() as tmp:
            cursor_dir = os.path.join(tmp, ".cursor")
            os.makedirs(cursor_dir)
            cfg_path = os.path.join(cursor_dir, "mcp.json")
            with open(cfg_path, "w", encoding="utf-8") as f:
                json.dump({"mcpServers": {"other": {"command": "node", "args": ["other.js"]}}}, f)

            env = os.environ.copy()
            env["HOME"] = tmp
            env["USERPROFILE"] = tmp

            res_in = subprocess.run(
                ["node", install_js, "--install-mcp"],
                text=True,
                encoding="utf-8",
                capture_output=True,
                env=env,
                timeout=15,
            )
            self.assertEqual(res_in.returncode, 0, res_in.stderr + res_in.stdout)
            self.assertIn("Registered sudd Local MCP", res_in.stdout)
            self.assertTrue(os.path.isfile(cfg_path + ".bak-sudd"))
            with open(cfg_path, "r", encoding="utf-8") as f:
                after_in = json.load(f)
            self.assertIn("other", after_in["mcpServers"])
            self.assertIn("sudd", after_in["mcpServers"])
            self.assertTrue(after_in["mcpServers"]["sudd"]["args"][0].endswith("mcp_server.py"))

            res_out = subprocess.run(
                ["node", install_js, "--uninstall-mcp"],
                text=True,
                encoding="utf-8",
                capture_output=True,
                env=env,
                timeout=15,
            )
            self.assertEqual(res_out.returncode, 0, res_out.stderr + res_out.stdout)
            self.assertIn("Removed sudd Local MCP", res_out.stdout)
            with open(cfg_path, "r", encoding="utf-8") as f:
                after_out = json.load(f)
            self.assertIn("other", after_out["mcpServers"])
            self.assertNotIn("sudd", after_out["mcpServers"])


if __name__ == "__main__":
    unittest.main()
