#!/usr/bin/env python3
"""
代码分析测试
检查MCP服务器代码结构是否正确
"""

import re
import sys
from pathlib import Path

def check_file_exists(filepath, description):
    """检查文件是否存在"""
    if Path(filepath).exists():
        print(f"✅ {description}: {filepath}")
        return True
    else:
        print(f"❌ {description} 不存在: {filepath}")
        return False

def check_file_content(filepath, patterns, description):
    """检查文件内容是否包含特定模式"""
    try:
        content = Path(filepath).read_text()
        all_found = True
        for pattern in patterns:
            if re.search(pattern, content):
                print(f"✅ {description} - 找到: {pattern}")
            else:
                print(f"❌ {description} - 未找到: {pattern}")
                all_found = False
        return all_found
    except Exception as e:
        print(f"❌ 读取 {filepath} 失败: {e}")
        return False

def main():
    project_dir = Path("/app/auto-mcp-upload/data/3798")
    checks_passed = 0
    total_checks = 0

    print("=" * 60)
    print("代码结构检查")
    print("=" * 60)
    print()

    # 检查关键文件
    files_to_check = [
        ("pyproject.toml", "项目配置文件"),
        ("src/server.py", "MCP服务器主文件"),
        ("src/config.py", "配置文件"),
        ("src/tools/devicehub_tools.py", "设备中心工具"),
        ("src/tools/digitaltwins_tools.py", "数字孪生工具"),
        ("src/tools/data_tools.py", "数据工具"),
        ("src/tools/dm_tools.py", "设备管理工具"),
        ("src/tools/marketplace_tools.py", "市场工具"),
    ]

    for filename, description in files_to_check:
        total_checks += 1
        if check_file_exists(project_dir / filename, description):
            checks_passed += 1

    print()

    # 检查pyproject.toml配置
    print("=" * 60)
    print("pyproject.toml 配置检查")
    print("=" * 60)
    print()

    pyproject_patterns = [
        r'name\s*=\s*"iflow-mcp_',
        r'\[project\.scripts\]',
        r'mcp\[cli\]',
        r'litmussdk',
    ]

    total_checks += len(pyproject_patterns)
    for pattern in pyproject_patterns:
        if check_file_content(project_dir / "pyproject.toml", [pattern], "pyproject.toml"):
            checks_passed += 1

    print()

    # 检查server.py的MCP工具定义
    print("=" * 60)
    print("server.py MCP工具定义检查")
    print("=" * 60)
    print()

    server_patterns = [
        r'def get_tool_definitions',
        r'from mcp\.server import Server',
        r'mcp\.call_tool',
        r'mcp\.list_tools',
        r'async def run_stdio_server',
        r'Tool\s*\(',
    ]

    total_checks += len(server_patterns)
    for pattern in server_patterns:
        if check_file_content(project_dir / "src/server.py", [pattern], "server.py"):
            checks_passed += 1

    print()

    # 检查config.py的stdio配置
    print("=" * 60)
    print("config.py STDIO配置检查")
    print("=" * 60)
    print()

    config_patterns = [
        r'ENABLE_STDIO',
        r'os\.getenv\("ENABLE_STDIO"',
        r'"true"',
    ]

    total_checks += len(config_patterns)
    for pattern in config_patterns:
        if check_file_content(project_dir / "src/config.py", [pattern], "config.py"):
            checks_passed += 1

    print()
    print("=" * 60)
    print(f"检查结果: {checks_passed}/{total_checks} 项通过")
    print("=" * 60)

    if checks_passed == total_checks:
        print("✅ 所有检查通过！")
        return 0
    else:
        print(f"❌ 有 {total_checks - checks_passed} 项检查失败")
        return 1

if __name__ == "__main__":
    sys.exit(main())