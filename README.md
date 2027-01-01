# 言の葉・書院

[进入书院](https://wujikei.github.io/) · [学习网站和 Android 源码](https://github.com/wujikei/kotonoha-shoin) · [图版出处](https://github.com/wujikei/kotonoha-shoin/blob/main/图版与底本.md)

这是网站的发布仓库。只取发布脚本：`git clone --single-branch --branch main https://github.com/wujikei/wujikei.github.io.git`。

- `site.yml` 手动构建书院主分支和经过 SHA-256 核验的常用原件，发布到 GitHub Pages。另存当期的散列脚本和样式，并把最近两次成功发布的资源包含在站点内，避免用户打开旧页面后点进新章节时找不到文件。`/edition.txt` 为实际构建的源码提交号。
- `v1-voice`、`v1-relief`、`v1-streets`、`v1-exhibits`、`v1-books`、`v1-views`、`v1-woodcuts` 是只存对应静态文件的发布分支，不合并到主分支。它们由 `library.yml` 按主工程 android-v1.3.0 的清单逐卷生成。人物图版从 exhibits 取；教学与封面版画随页面发布。打开城镇街景时，`venue-cells.py` 提供同一地名表的空间分区，不必为了几个路口下载整份县志。若原件变更，另建版本并核验后再改源码中的引用。
- `recordings.yml` 手动取主库中指定版本的录音清单，逐包、逐文件校验。教学 WAV 用 FLAC 的校验模式无损生成 `v2-voice`，并为不支持 FLAC 的浏览器保留核心课文、五十音与伴读的原始 WAV；`v1-dict-*` 按词典音行直接沿用源包的可寻址音频块。`v1-tales-*` 存放童话逐页的无损原声。文件名取内容摘要：先发布新录音再部署引用它的网页，保留旧版还在使用的文件。
- 主工程在本地运行时直接用完整原件目录，不需要上述分支。
- `reader-5b70db4` 是自选的书页录音制作工具镜像，独立于教学录音。手动执行 `reader.yml` 后，`reader-model.py` 按清单核对 Fusor 的 Qwen3-TTS 0.6B Base 网页模型，将大文件按 16 MiB 分片，不改变内容。可用 `python reader-model.py /path/to/verified/model` 直接从本地复建。模型许可和上游说明保留在分支中。
- 个人学习进度只在浏览器或设备里保存。切换在线版、本地版与安卓版时，请在设置导出与导入学习记录。

© wujikei，原创内容保留所有权利。第三方资料按各自原许可使用。
