import json
import os
from typing import Dict, Optional
from .base import BaseComponent


class UserManager(BaseComponent):
    def __init__(self):
        super().__init__()
        self._users_file = os.path.join(self._data_dir, "users.json")
        self._users = self._load_users()
    
    def _load_users(self) -> Dict[str, str]:
        if os.path.exists(self._users_file):
            with open(self._users_file, "r", encoding="utf-8") as f:
                return json.load(f)
        return {"admin": "admin"}
    
    def _save_users(self):
        with open(self._users_file, "w", encoding="utf-8") as f:
            json.dump(self._users, f, ensure_ascii=False, indent=2)
    
    def add_user(self, username: str, password: str) -> bool:
        if username in self._users:
            return False
        self._users[username] = password
        self._save_users()
        return True
    
    def delete_user(self, username: str) -> bool:
        if username == "admin":
            return False
        if username in self._users:
            del self._users[username]
            self._save_users()
            return True
        return False
    
    def authenticate(self, username: str, password: str) -> bool:
        return self._users.get(username) == password
    
    def list_users(self) -> list:
        return list(self._users.keys())
    
    def run(self):
        print("\n=== 用户管理 ===")
        
        while True:
            print("\n用户管理菜单：")
            print("1. 添加用户")
            print("2. 删除用户")
            print("3. 查看用户列表")
            print("0. 返回")
            
            choice = input("请输入选项：")
            
            if choice == "0":
                break
            elif choice == "1":
                username = input("请输入新用户名：")
                password = input("请输入密码：")
                if self.add_user(username, password):
                    print("用户添加成功！")
                else:
                    print("用户名已存在！")
            elif choice == "2":
                username = input("请输入要删除的用户名：")
                if self.delete_user(username):
                    print("用户删除成功！")
                else:
                    print("删除失败！用户不存在或不能删除管理员！")
            elif choice == "3":
                users = self.list_users()
                print("\n用户列表：")
                for user in users:
                    print(f"- {user}")
            else:
                print("无效选项！")