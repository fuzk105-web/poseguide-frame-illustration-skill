# Expo iOS 相机应用交付技能

把相机、动态模板、账号内购与 TestFlight 交付连成一条可验证的开发流程。适用于 Codex 的 Expo / React Native iOS 项目。

它帮助定位“模板慢”“校准延迟”“购买卡住”究竟发生在哪一层，保护原图与多风格绑定，并区分代码实现、原生编译、真机验收和正式发布。

## 使用

把整个 `expo-ios-camera-release` 文件夹放进本机技能目录，例如 `~/.codex/skills/`，然后提出具体任务：

> 使用 $expo-ios-camera-release，检查我的相机应用准备 TestFlight 还缺什么，先验证动态模板、实况保存和购买恢复，不要直接公开发布。

三个参考文件按需覆盖相机和素材、账号和购买、发布验收。附带一个只读 IPA 审计工具，使用 Python 3.10+ 标准库，不需要访问账号或网络：

```sh
python scripts/audit_ipa.py candidate.ipa --expected-version 1.0.0 --max-bytes 2000000000
python -m unittest discover -s scripts -p "test_*.py"
```

体积上限只是调用示例，不是所有应用的统一要求。可选 SHA-256 清单用来验证已验收资源是否完整打包；具体格式见发布参考。

## 公开范围

这里只含重新整理的通用工作方法、官方资料链接和人工构造的测试样例。不包含原应用源码、模板照片、动画成品、后台配置、联系信息、日志、证书或密钥。

本技能不会保证审核通过，也不会把自动测试替代真机验收；不会自动建立账号、购买服务或发布应用。
