"""图库配置与请求来源。自建站和官方站共用一套 v1 接口。"""
from __future__ import annotations

import os
import ipaddress
from urllib.parse import urlsplit

# 环境变量只设置新安装的默认值，不能让自建主机成为旧版迁移目标。
OFFICIAL_GALLERY_HOST = 'twf.xlinxc.cn'
DEFAULT_GALLERY_BASE_URL = (
    os.environ.get('TODAYWAIFU_GALLERY_BASE_URL') or f'https://{OFFICIAL_GALLERY_HOST}/v1'
).strip().rstrip('/')
LEGACY_GALLERY_HOSTS = tuple(
    host.strip().lower()
    for host in (
        os.environ.get('TODAYWAIFU_LEGACY_GALLERY_HOSTS') or 'twfapi.xlinxc.cn'
    ).split(',')
    if host.strip()
)


def gallery_origin(url: str) -> tuple[str, str, int] | None:
    """比较协议、主机和有效端口。非法 URL 不允许携带图库令牌。"""
    if not url or any(c.isspace() or ord(c) < 32 or c == '\\' for c in url):
        return None
    try:
        parts = urlsplit(url)
        host, port = parts.hostname, parts.port
    except ValueError:
        return None
    if parts.scheme not in {'http', 'https'} or not host or parts.username is not None:
        return None
    if port == 0 or parts.netloc.endswith(':') or '%' in host or not host.strip('.'):
        return None
    return parts.scheme, host, port or (443 if parts.scheme == 'https' else 80)


def _local_host(host: str) -> bool:
    if host == 'localhost':
        return True
    try:
        addr = ipaddress.ip_address(host)
    except ValueError:
        return False
    return addr.is_loopback or (addr.is_private and not addr.is_link_local and not addr.is_unspecified)


def normalize_gallery_base_url(value: object, *, custom: bool = False) -> str:
    """自建模式不猜测空地址；兼容模式保留旧版前缀及已填的完整接口。"""
    raw = str(value or '').strip().rstrip('/')
    if not raw and not custom:
        raw = DEFAULT_GALLERY_BASE_URL
    origin = gallery_origin(raw)
    if not origin or '?' in raw or '#' in raw:
        return ''
    scheme, host, _ = origin
    path = urlsplit(raw).path
    if custom:
        if host.rstrip('.') in {OFFICIAL_GALLERY_HOST, *LEGACY_GALLERY_HOSTS}:
            return ''
        if scheme == 'http' and not _local_host(host):
            return ''
        if path and (not path.endswith('/v1') or '..' in path.split('/')):
            return ''
    return raw if path else f'{raw}/v1'
