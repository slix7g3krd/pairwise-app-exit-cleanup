# pairwise-app-exit-cleanup

## 领域

应用开发

## 主题

退出流程与清理顺序

## 说明

清理按可取消流程、任务按断点记录、结果按用户可见。

## 目录

- `desktop/__init__.py`
- `desktop/exitcleanup.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_exitcleanup.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
