---
domain:
- cv
- nlp
- audio
- multi-modal
- AutoML
tags: #自定义标签
- test
datasets: #关联数据集
  evaluation:
  - iic/ICDAR13_HCTR_Dataset
  test:
  - iic/MTWI
  train:
  - iic/SIBR
models:
- iic/ofa_ocr-recognition_general_base_zh
deployspec:
  entry_file: gradio/app.py
license: Apache License 2.0
---

# Clone with HTTP

```bash
 git clone https://www.modelscope.ai/studios/xiaoyao9184/modelscope-sync-action.git
```
