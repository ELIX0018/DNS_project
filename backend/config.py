import json
import os
from typing import List, Dict


class FilterConfig:
    def __init__(self, config_file: str = None):
        self.config_file = config_file or os.path.join(os.path.dirname(__file__), 'config.json')
        self.blocked_domains: List[str] = []
        self.blocked_keywords: List[str] = []
        self.blocked_ips: List[str] = []
        self.upstream_dns: str = '8.8.8.8'
        self.timeout: float = 5.0
        self.port: int = 53
        
        self._load_config()

    def _load_config(self):
        """
        从配置文件加载配置
        """
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.blocked_domains = data.get('blocked_domains', [])
                    self.blocked_keywords = data.get('blocked_keywords', [])
                    self.blocked_ips = data.get('blocked_ips', [])
                    self.upstream_dns = data.get('upstream_dns', '8.8.8.8')
                    self.timeout = data.get('timeout', 5.0)
                    self.port = data.get('port', 53)
            except Exception as e:
                print(f"加载配置文件失败: {e}")
                self._create_default_config()
        else:
            self._create_default_config()

    def _create_default_config(self):
        """
        创建默认配置
        """
        self.blocked_domains = [
            'doubleclick.net',
            'googlesyndication.com',
            'google-analytics.com',
            'ads.google.com',
            'facebook.com',
            'twitter.com'
        ]
        self.blocked_keywords = [
            'ads',
            'ad.',
            'banner',
            'track',
            'analytics',
            'pixel'
        ]
        self.blocked_ips = []
        self.save_config()

    def save_config(self):
        """
        保存配置到文件
        """
        try:
            data = {
                'blocked_domains': self.blocked_domains,
                'blocked_keywords': self.blocked_keywords,
                'blocked_ips': self.blocked_ips,
                'upstream_dns': self.upstream_dns,
                'timeout': self.timeout,
                'port': self.port
            }
            
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=4, ensure_ascii=False)
        except Exception as e:
            print(f"保存配置文件失败: {e}")

    def add_domain(self, domain: str) -> bool:
        """
        添加要屏蔽的域名
        """
        domain = domain.lower().strip()
        if domain and domain not in self.blocked_domains:
            self.blocked_domains.append(domain)
            self.save_config()
            return True
        return False

    def remove_domain(self, domain: str) -> bool:
        """
        移除屏蔽的域名
        """
        domain = domain.lower().strip()
        if domain in self.blocked_domains:
            self.blocked_domains.remove(domain)
            self.save_config()
            return True
        return False

    def add_keyword(self, keyword: str) -> bool:
        """
        添加要屏蔽的关键词
        """
        keyword = keyword.lower().strip()
        if keyword and keyword not in self.blocked_keywords:
            self.blocked_keywords.append(keyword)
            self.save_config()
            return True
        return False

    def remove_keyword(self, keyword: str) -> bool:
        """
        移除屏蔽的关键词
        """
        keyword = keyword.lower().strip()
        if keyword in self.blocked_keywords:
            self.blocked_keywords.remove(keyword)
            self.save_config()
            return True
        return False

    def add_ip(self, ip: str) -> bool:
        """
        添加要屏蔽的IP地址
        """
        ip = ip.strip()
        if ip and ip not in self.blocked_ips:
            self.blocked_ips.append(ip)
            self.save_config()
            return True
        return False

    def remove_ip(self, ip: str) -> bool:
        """
        移除屏蔽的IP地址
        """
        ip = ip.strip()
        if ip in self.blocked_ips:
            self.blocked_ips.remove(ip)
            self.save_config()
            return True
        return False

    def get_config(self) -> Dict:
        """
        获取当前配置
        """
        return {
            'blocked_domains': self.blocked_domains,
            'blocked_keywords': self.blocked_keywords,
            'blocked_ips': self.blocked_ips,
            'upstream_dns': self.upstream_dns,
            'timeout': self.timeout,
            'port': self.port
        }
