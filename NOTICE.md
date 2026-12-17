# 来源、版权与许可

核对日期为 2026 年 12 月 17 日。本文记录 [LAMDA-BBO 英文论文模板](https://github.com/lamda-bbo/latex-template) 的来源及分发范围。

**本仓库未为整套模板授予开源许可。** 仓库访问权限仅用于获授权的协作。公开、转发或另行许可前，应向相关权利人确认范围。下列第三方许可各自适用于相应作品。`LICENSES/` 中的文件不改变本项目其他内容的权利归属。

## 版式来源

本版沿用本项目 v2 的双标识页眉、英文样稿、TikZ 绘图和模拟脚本，调整了署名、PDF 元数据及致谢。样稿署名是占位符，不能据此认定模板作者或权利人。

| 参考资料 | 核实到的出处 | 参考范围 |
| --- | --- | --- |
| 用户提供的 `blue.pdf` | PDF 的作者字段为空，首页代码链接为 [Dodojordi/paper-templeta-arxiv](https://github.com/Dodojordi/paper-templeta-arxiv)（保留原拼写）。核对时该地址返回 404。[Dodojordi](https://github.com/Dodojordi) 的 GitHub 资料显示 Yizhuo Li，仅凭此链接无法确认该 PDF 或源模板的原作者及许可。 | 参照三页样稿的版心尺寸、标题双线、摘要框和图表编排。仓库不含原 PDF、截图、源模板、原图或 ByteSans 字体。 |
| [Seed1.5-VL Technical Report，arXiv:2505.07062](https://arxiv.org/abs/2505.07062) | [ByteDance Seed 官方报告页](https://seed.bytedance.com/en/public_papers/seed1-5-vl-technical-report) 署名 Seed Multimodal Team，arXiv 列出 Dong Guo、Faming Wu、Feida Zhu 等作者。[项目仓库](https://github.com/ByteDance-Seed/Seed1.5-VL) | 参考首页页眉和标题层次。 |
| [HyperAgents，arXiv:2603.19461](https://arxiv.org/abs/2603.19461) | Jenny Zhang、Bingchen Zhao、Wannan Yang、Jakob Foerster、Jeff Clune、Minqi Jiang、Sam Devlin、Tatiana Shavrina。[项目仓库](https://github.com/facebookresearch/HyperAgents) | 参考摘要下方集中展示资源链接的方式。 |

以上三项用于观察版式。发布文件未收录这些作品的论文正文、代码、数据、图形、字体文件或编译件。引用项目链接方便溯源，不表示相关团队认可本模板或授权使用其品牌。

## 标识与机构名称

- **南京大学校标**　[盾形校标 PDF](assets/nju-emblem.pdf) 由 [NJUVisual](https://github.com/nju-lug/NJUVisual) 的 `\njuemblem{!}{32mm}` 导出。校标属于南京大学的视觉标识，请遵循[南京大学校标使用规范](https://www.nju.edu.cn/ndgk/ndbs/ndxb.htm)。[宏包](https://ctan.org/pkg/njuvisual) 版权归 Nanjing University Linux User Group（2021–2022），维护者为 Yu Xiong，采用 LPPL 1.3c 或更高版本。宏包许可不能替代校标使用授权。编译模板无需安装 NJUVisual。
- **LAMDA-BBO 组标**　[组标 JPEG](assets/lamda-bbo.jpg) 取自 [LAMDA-BBO GitHub 组织](https://github.com/lamda-bbo) 的[公开头像](https://avatars.githubusercontent.com/u/114651287?v=4)。原图按原色收录，仅在排版时裁去白边。标识的相关权利归原权利人所有，公开展示不代表授予独立再分发许可。
- **使用范围**　本私有仓库收录上述两份图形，并在样稿及 [PDF 预览](preview.pdf) 首页展示。此次收录不授予额外的复制、修改、再分发或品牌使用许可。另作他用时请按相关机构要求确认授权。更换单位或匿名投稿时，可按 [README](README.md#首页双标识) 隐藏或替换标识，并同步检查机构署名和资源链接。

## 摘要资源图标

GitHub 和 Hugging Face 图标分别使用 [Simple Icons 16.40.0 的 GitHub 路径](https://github.com/simple-icons/simple-icons/blob/16.40.0/icons/github.svg)和 [Hugging Face 路径](https://github.com/simple-icons/simple-icons/blob/16.40.0/icons/huggingface.svg)。`lamda-bbo.sty` 用 TikZ 的 `svg.path` 库按模板强调色绘制这两枚图标，并用圆和椭圆绘制 Project Page 的地球图标。三个 `example.com` 链接均为演示占位符。

Simple Icons 项目采用 [CC0 1.0](https://github.com/simple-icons/simple-icons/blob/16.40.0/LICENSE.md)。其[声明](https://github.com/simple-icons/simple-icons/blob/16.40.0/DISCLAIMER.md)说明，具体图标可能另有权利限制。品牌和商标权归各自权利人所有。请参阅 [GitHub](https://github.com/logos) 和 [Hugging Face](https://huggingface.co/brand) 的品牌说明。

## 样稿、图表和文献

`figures/overview.tex` 中的流程图和搜索轨迹由项目内的 TikZ 路径绘制。`scripts/make_figures.py` 用 Python 标准库生成模拟查询，用 Matplotlib 生成 `figures/success.pdf`、`figures/timing.pdf` 及两份 `*-rows.tex` 数据行。没有使用外部数据集或论文插图。图表只说明排版和随机搜索的简化模型。

`references.bib` 收录两条研究背景文献的书目信息。样稿数值均由示例公式或模拟得到，未转录下列论文的实验结果。

- James Bergstra、Yoshua Bengio，[Random Search for Hyper-Parameter Optimization](https://www.jmlr.org/papers/v13/bergstra12a.html)，JMLR 13(10)，2012。
- Jasper Snoek、Hugo Larochelle、Ryan P. Adams，[Practical Bayesian Optimization of Machine Learning Algorithms](https://proceedings.neurips.cc/paper/2012/hash/05311655a15b75fab86956663e1819cd-Abstract.html)，NeurIPS 25，2012。

## PDF 中实际嵌入的字体

`preview.pdf` 及统计图按需嵌入字体子集。仓库未单独提供可安装字体。请保留与这些 PDF 对应的字体声明和许可文本。

| 字体与位置 | 作者及来源 | 许可文件 |
| --- | --- | --- |
| Montserrat Medium / Bold，标题与无衬线文字 | Julieta Ulanovsky 设计，[The Montserrat Project Authors](https://github.com/JulietaUla/Montserrat)。[TeX 包](https://ctan.org/pkg/montserrat) 1.03 的支持文件由 Michael Sharpe 编写（2017–2019，LPPL 1.3 或更高版本）。 | 字体使用 [SIL OFL 1.1](LICENSES/Montserrat-OFL.txt)。 |
| Latin Modern，正文、公式和等宽文字 | [Bogusław Jackowski、Janusz M. Nowacki](https://ctan.org/pkg/lm)（2003–2021），基于 Donald E. Knuth 的 Computer Modern。 | [GUST Font License 1.0](LICENSES/Latin-Modern-GUST.txt)，其中引用 [LPPL 1.3c](LICENSES/LPPL-1.3c.txt) 或更高版本。 |
| DejaVu Sans Regular / Bold，两份统计图及预览中的相应图形 | [DejaVu 项目](https://github.com/dejavu-fonts/dejavu-fonts)，使用 Matplotlib 3.10.0 附带版本。原字形含 Bitstream Vera（© 2003 Bitstream, Inc.）及 Arev（© 2006 Tavmjong Bah）来源。 | [Matplotlib 随附的 DejaVu 声明与许可](LICENSES/DejaVu.txt)，含 Bitstream Vera 和 Arev 条款及 DejaVu 修改声明。 |

## 编译和重建依赖

下列软件由本地环境或编译服务提供，仓库未打包其程序、宏包和源代码。以下按 TeX Live 2026 的包目录和文件声明归类，具体版本及传递依赖的条款以各软件随附说明为准。

- [LaTeX](https://www.latex-project.org/lppl/) 的 `article`、`inputenc`、`fontenc`，以及 `geometry`、`microtype`、`amsmath`、`amsthm`、`graphicx`、`booktabs`、`tabularx`、`xcolor`、`colortbl`、`etoolbox`、`caption`、`subcaption`、`tcolorbox`、`hyperref`、`cleveref`、[natbib 和 plainnat](https://ctan.org/pkg/natbib) 等使用不同版本的 LPPL。可在 [CTAN](https://ctan.org/) 按包名查阅。
- `amssymb.sty` 来自美国数学学会的 [AMSFonts](https://ctan.org/pkg/amsfonts)。该样式文件的文件头允许原样复制，修改后分发须更名。AMS 字体本身采用 OFL。
- [PGF/TikZ](https://ctan.org/pkg/pgf) 由 Till Tantau 发起，代码按 LPPL 或 GPL 条款提供。[enumitem](https://ctan.org/pkg/enumitem) 和 [titlesec](https://ctan.org/pkg/titlesec) 由 Javier Bezos 编写，采用 MIT 许可。
- [pdfTeX](https://ctan.org/pkg/pdftex)、[BibTeX](https://ctan.org/pkg/bibtex) 和 [latexmk](https://ctan.org/pkg/latexmk) 的 CTAN 许可分类分别为 GPL、Knuth License 和 GPL v2。
- 重建图表需要 [Python](https://docs.python.org/3/license.html)（PSF License 等）和 [Matplotlib](https://matplotlib.org/3.10.0/project/license.html)（由 John Hunter 发起，Matplotlib 开发团队维护，使用基于 PSF 许可的 Matplotlib 许可）。
