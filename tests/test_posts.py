import pytest

def test_service_alive(api, base_url):
    """冒烟：核心接口可达"""
    resp = api.get(f"{base_url}/posts/1", timeout=10)
    assert resp.status_code == 200

def test_get_post_fields(api, base_url):
    """正常路径：按 id 拿 post，校验字段完整性"""
    resp = api.get(f"{base_url}/posts/1", timeout=10)
    assert resp.status_code == 200
    data = resp.json()
    assert data["id"] == 1
    assert isinstance(data["userId"], int)
    assert isinstance(data["title"], str)

@pytest.mark.parametrize("bad_id", [0, -1, 99999])
def test_get_post_not_found(api, base_url, bad_id):
    """边界：不存在的 id"""
    resp = api.get(f"{base_url}/posts/{bad_id}", timeout=10)
    # JSONPlaceholder 对不存在的 id 返回 404 或空对象，以你实际运行结果为准
    assert resp.status_code in (404, 200)
    if resp.status_code == 200:
        assert resp.json() == {}

def test_get_post_invalid_param(api, base_url):
    """异常参数：非数字 id"""
    resp = api.get(f"{base_url}/posts/abc", timeout=10)
    assert resp.status_code == 404