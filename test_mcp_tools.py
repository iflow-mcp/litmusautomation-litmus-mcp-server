#!/usr/bin/env python3
"""
测试MCP服务器工具定义
验证服务器是否正确定义了所有工具
"""

import sys
import os

# 添加src目录到Python路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

try:
    from server import get_tool_definitions

    print("✅ 成功导入get_tool_definitions函数")
    print()

    tools = get_tool_definitions()
    print(f"✅ 成功获取工具定义，共 {len(tools)} 个工具:")
    print()

    for i, tool in enumerate(tools, 1):
        print(f"{i}. {tool.name}")
        print(f"   描述: {tool.description[:80]}..." if len(tool.description) > 80 else f"   描述: {tool.description}")
        print(f"   参数: {list(tool.inputSchema.get('properties', {}).keys())}")
        print()

    print("=" * 60)
    print(f"✅ 测试通过！MCP服务器定义了 {len(tools)} 个工具")
    print("=" * 60)

except ImportError as e:
    print(f"❌ 导入失败: {e}")
    sys.exit(1)
except Exception as e:
    print(f"❌ 测试失败: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)