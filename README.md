# ByteForensic · 规则库

ByteForensic 引擎使用的 YAML 规则与知识库，29 个文件，约 27 MB。

引擎本身在 [ByteForensic](https://github.com/inuyatadahiro/ByteForensic)（TkrGhost / AGST 算法）。
这里是「数据层」：格式识别、密码特征、语法判定、来源溯源、结论模板。**不含代码。**

## 文件清单

### 格式识别

| 文件 | 用途 |
|---|---|
| `formats_core.yaml` | 主库，3,482 条，魔数 + 结构 + 扩展名 |
| `formats_full_clean.yaml` | 全库，含「这是什么」中文说明 |
| `formats_offset.yaml` | 按偏移量识别的格式 |
| `formats_rare.yaml` / `formats_xml.yaml` | 罕见格式 / XML 系 |
| `dict_full.yaml` | 主字典（15 MB，最大的一份） |
| `firmware_dict.yaml` / `game_dict.yaml` | 固件 / 游戏资源格式 |
| `pe_struct.yaml` | PE 结构规则 |
| `structure_signals.yaml` | 结构信号 |

### 语法与语言

| 文件 | 用途 |
|---|---|
| `syntax_sig_tier1/2/3.yaml` | 语法特征三级递进判定 |
| `syntax_families.yaml` | 语法族谱 |
| `grammar_lexicon.yaml` | 词法/语法词典（文本语种判定） |
| `source_lang_dict.yaml` | 源码语言判定 |

### 密码学

| 文件 | 用途 |
|---|---|
| `crypto_hints.yaml` | 熵判定 → 容器头算法识别 → 下一步建议，三层结构 |
| `crypto_container.yaml` | 加密容器特征 |
| `text_crypto.yaml` | 纯文本层：编码 / 古典密码 / 哈希 / 字符集 |
| `forensic_ranges.yaml` | 取证区间定义 |
| `timestamp_rules.yaml` | 时间戳规则 |

### 威胁信号与结论

| 文件 | 用途 |
|---|---|
| `plaintext_signal.yaml` | 明文威胁信号 |
| `maldoc_signals.yaml` | 恶意文档信号 |
| `container_risks.yaml` | 容器风险评估 |
| `provenance.yaml` / `ai_provenance.yaml` | 来源溯源（安装器 / SFX / AI 生成） |
| `conclusion_templates.yaml` / `templates_cold.yaml` | 结论文案模板 |
| `security_advice.yaml` | 安全建议 |
| `visible_watermarks/*.png` | AI 水印 alpha 模板（豆包 / 即梦） |

## 格式约定

引擎自带一个精简 YAML 解析器（MiniYaml），**不支持多行标量**：

- 长文本一律写成单行、双引号包裹
- 数组用 `-` 开头，同层缩进一致
- 注释用 `#`，**资源文件注释会被保留**（不像源码会被编译掉）

改完请跑仓库自带的 schema 校验（见 `CONTRIBUTING.md`）。

## 数据来源与准确性

这个库是**人工搜罗 + 蒸馏**得到的，覆盖计算机历史上出现过的文件类型和图形格式。
**来源混杂，部分条目的出处已无法追溯；人工标注可能存在错误。**

- 发现某条规则不对 → 直接提 PR 修
- 认为某条内容侵犯了你的权利 → 看 [TAKEDOWN.md](TAKEDOWN.md)，联系作者下架或修改

详见 [PROVENANCE.md](PROVENANCE.md)。

## 许可

CC BY-SA 4.0，见 [LICENSE](LICENSE)。来源不明部分的处理见 PROVENANCE。
