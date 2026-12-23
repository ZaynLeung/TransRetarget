# TransRetarget
Code of IROS 2026"TransRetarget: A Human-Robot Hand Motion Retargeting Framework Based on Temporal-Spatial Transformer"

# TransHandR 安装与环境说明
## 环境要求

- Python 3.10
- 操作系统：Windows 11

## 安装步骤

1. 安装 Python 3.10（建议使用 Anaconda 或 Miniconda 管理环境）
2. 创建新环境并激活：
	```bash
	conda create -n handsformer python=3.10
	conda activate handsformer
	```
3. 安装 requirements.txt 中的依赖：
	```bash
	pip install -r requirements.txt
	```

> 注意：如遇到 torch/torchvision 安装问题，请前往 [PyTorch 官网](https://pytorch.org/get-started/locally/) 选择对应 CUDA 版本的 wheel 包进行安装。

# 使用说明
代码结构：参考[代码结构](代码结构.md)。

## 本地配置机器人 URDF

URDF（`.urdf`）可能受制造商或其他第三方的版权及分发许可限制，本仓库不再随新提交分发这些文件。请从机器人制造商或经授权的上游来源获取所需型号的 URDF，并遵守其许可条款。本项目的许可证不授予再分发第三方 URDF 或配套网格的权利。

运行仿真前，将 URDF 放到脚本或配置指定的本地路径（通常在 `dataset/robot/<型号>/` 下）；若 URDF 引用了网格文件，请一并准备获授权的网格，并保留其相对路径。已有的本地 URDF 可以继续使用，代码和配置中的引用路径不变。请勿强制将这些文件加入 Git。

## 本地数据集

HDF5 数据文件（`.h5`，包括原始采集数据、处理后的数据和备份）仅保存在本地，不提交到 Git。运行训练、测试或回放前，请从获授权的来源获取数据，并放到脚本或配置指定的路径。或者自行采集数据，本项目不需要很多数据，实际使用自己的数据采集装置采集约8000至10000帧人手数据应该就足够(未系统测试过)。训练模型效果差大概率是没有对齐尺度或坐标系。

## 联系方式

如有数据采集对齐、格式、训练问题、均可邮件联系liangzysysu@163.com，主题添加“TransRetarget”，请由人类撰写邮件。

## 许可证

TransRetarget 当前版本中由项目权利人授权的原创代码和文档采用 [MIT + NO CLAUDE License（MITNC-1.0）](LICENSE)，自定义 SPDX 标识为 `LicenseRef-MITNC-1.0`。该许可证不向第 2 条定义的排除方授予权利，完整条款以许可证正文为准。

第三方代码、机器人模型和网格等资产仍适用各自的许可。本次变更不撤销此前已按 MIT 许可获得的权利。
