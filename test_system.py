#!/usr/bin/env python3
"""
团队知识库管理工具系统测试脚本
"""

import requests
import json
import time

# 配置
API_BASE = "http://127.0.0.1:8001/api/v1"
TEST_USER = {
    "username": "testuser",
    "email": "test@example.com", 
    "password": "test123456",
    "first_name": "Test",
    "last_name": "User"
}

def test_api_health():
    """测试API健康状态"""
    print("🔍 测试API健康状态...")
    try:
        response = requests.get("http://127.0.0.1:8001/health")
        if response.status_code == 200:
            print("✅ API服务正常运行")
            print(f"   响应: {response.json()}")
            return True
        else:
            print(f"❌ API服务异常: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ 无法连接到API服务: {e}")
        return False

def test_user_registration():
    """测试用户注册"""
    print("\n🔍 测试用户注册...")
    try:
        response = requests.post(f"{API_BASE}/auth/register", json=TEST_USER)
        if response.status_code == 200:
            print("✅ 用户注册成功")
            return True
        elif response.status_code == 400 and "已存在" in response.text:
            print("✅ 用户已存在（跳过注册）")
            return True
        else:
            print(f"❌ 注册失败: {response.status_code} - {response.text}")
            return False
    except Exception as e:
        print(f"❌ 注册请求失败: {e}")
        return False

def test_user_login():
    """测试用户登录"""
    print("\n🔍 测试用户登录...")
    try:
        login_data = {
            "username_or_email": TEST_USER["username"],
            "password": TEST_USER["password"]
        }
        response = requests.post(f"{API_BASE}/auth/login", json=login_data)
        if response.status_code == 200:
            data = response.json()
            print("✅ 用户登录成功")
            print(f"   用户: {data['user']['username']}")
            return data["access_token"]
        else:
            print(f"❌ 登录失败: {response.status_code} - {response.text}")
            return None
    except Exception as e:
        print(f"❌ 登录请求失败: {e}")
        return None

def test_protected_endpoint(token):
    """测试受保护的端点"""
    print("\n🔍 测试受保护的端点...")
    try:
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.get(f"{API_BASE}/auth/me", headers=headers)
        if response.status_code == 200:
            data = response.json()
            print("✅ 受保护端点访问成功")
            print(f"   当前用户: {data['username']} ({data['email']})")
            return True
        else:
            print(f"❌ 访问失败: {response.status_code} - {response.text}")
            return False
    except Exception as e:
        print(f"❌ 请求失败: {e}")
        return False

def test_document_creation(token):
    """测试文档创建"""
    print("\n🔍 测试文档创建...")
    try:
        headers = {"Authorization": f"Bearer {token}"}
        doc_data = {
            "title": "测试文档",
            "content": "这是一个测试文档的内容",
            "content_type": "markdown",
            "space_id": 1,  # 默认空间
            "tags": []
        }
        response = requests.post(f"{API_BASE}/documents", json=doc_data, headers=headers)
        if response.status_code == 200:
            data = response.json()
            print("✅ 文档创建成功")
            print(f"   文档ID: {data['id']}")
            print(f"   文档标题: {data['title']}")
            return data["id"]
        else:
            print(f"❌ 文档创建失败: {response.status_code} - {response.text}")
            return None
    except Exception as e:
        print(f"❌ 请求失败: {e}")
        return None

def test_document_list(token):
    """测试文档列表"""
    print("\n🔍 测试文档列表...")
    try:
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.get(f"{API_BASE}/documents", headers=headers)
        if response.status_code == 200:
            data = response.json()
            print("✅ 文档列表获取成功")
            print(f"   总文档数: {data.get('total', 0)}")
            if data.get('documents'):
                print(f"   当前页文档数: {len(data['documents'])}")
            return True
        else:
            print(f"❌ 文档列表获取失败: {response.status_code} - {response.text}")
            return False
    except Exception as e:
        print(f"❌ 请求失败: {e}")
        return False

def main():
    """主测试函数"""
    print("🚀 开始团队知识库管理工具系统测试")
    print("=" * 50)
    
    # 测试API健康状态
    if not test_api_health():
        print("\n❌ API服务不可用，请检查后端服务是否启动")
        return
    
    # 等待服务完全启动
    time.sleep(1)
    
    # 测试用户注册
    if not test_user_registration():
        print("\n❌ 用户注册测试失败")
        return
    
    # 测试用户登录
    token = test_user_login()
    if not token:
        print("\n❌ 用户登录测试失败")
        return
    
    # 测试受保护端点
    if not test_protected_endpoint(token):
        print("\n❌ 受保护端点测试失败")
        return
    
    # 测试文档创建
    doc_id = test_document_creation(token)
    if not doc_id:
        print("\n❌ 文档创建测试失败")
        return
    
    # 测试文档列表
    if not test_document_list(token):
        print("\n❌ 文档列表测试失败")
        return
    
    print("\n" + "=" * 50)
    print("🎉 所有测试通过！系统运行正常")
    print("\n📋 测试结果总结:")
    print("   ✅ API服务健康检查")
    print("   ✅ 用户注册功能")
    print("   ✅ 用户登录功能")
    print("   ✅ JWT认证机制")
    print("   ✅ 文档创建功能")
    print("   ✅ 文档列表功能")
    
    print("\n🌐 前端访问地址: http://localhost:5173")
    print("📚 API文档地址: http://127.0.0.1:8001/docs")

if __name__ == "__main__":
    main()