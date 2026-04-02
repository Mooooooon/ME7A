# ME7A

本项目是《第七史诗》的自动化黑盒测试助手，基于 MaaFramework 开发。

`./deps/docs` 为 MaaFramework 官方开发文档。

`./docs` 为 MaaFramework 快速开始模板附带文档。

`./assets` 为主要开发目录：

- [`assets/interface.json`](E:\Github\ME7A\assets\interface.json) 定义项目入口、控制器、资源与任务。
- [`assets/resource`](E:\Github\ME7A\assets\resource) 存放实际资源，重点包括 `pipeline`、`image`、`model`。
- 当前项目实际使用的 OCR 模型目录是 [`assets/resource/model/ocr`](E:\Github\ME7A\assets\resource\model\ocr)，不要默认依赖 `assets/MaaCommonAssets/OCR`。

除非有明确要求，否则不要改动框架相关内容。

有些目录在仓库中看起来是空的，这是因为项目使用了 Git 子模块；不要仅凭当前可见文件判断资源缺失。实际发行版通过 GitHub Actions 打包生成。
