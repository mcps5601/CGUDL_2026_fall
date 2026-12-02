# CGUDL_2026_fall

<p align="center">
  <img src="assets/banner.png" alt="深度學習" width="100%">
</p>

# 深度學習 🧠
- 📅 學期：`2026 Fall`
- 🧑‍🏫 授課教師：林英嘉（長庚大學人工智慧學系）
- 🧾 科目代碼：`A3475 (AI系)` & `A33X9 (資工系)`
- 💻 使用語言：Python (PyTorch / Hugging Face Transformers)
- 🗣️ 授課語言：中文（含部分英文教材）
- [`課程影片 YouTube 播放清單`]()
- 📝 [`期末專案分組表單`](https://docs.google.com/forms/d/e/1FAIpQLSc4L0jlYwFT5UvHpcUiGxtNjPaE-c9fh5HtKK2T4M7t__PGJw/viewform?usp=dialog)
- 📝 [`期末專案題目填寫表單`](https://docs.google.com/forms/d/e/1FAIpQLScRgy8C2cSHvlrjI-Q5QDeVfEC6878KRzIKJURtBt0QhKEAAA/viewform?usp=header)

| Week | Theme | Slide | Code | Slido | Video |
|:---:|---|:---:|:---:|:---:|:---:|
| 1 | 深度學習介紹以及本課程綱要 | [`.pdf`](slides/intro_0909.pdf) [`.pptx`](slides/intro_0909.pptx) | | [`slido`](https://app.sli.do/event/cqeiSvc56iZiJ9Q1i7dtKX) | |
| 2 | 神經網路與梯度下降（含基礎線性代數與微積分） | [`.pdf`](slides/nn_gd_0916.pdf) [`.pptx`](slides/nn_gd_0916.pptx) | | [`slido`](https://app.sli.do/event/cDYVUSNQekPwi47DSTWbCC) | |
| 3 | 反向傳播法 | [`.pdf`](slides/backprop_0923.pdf) [`.pptx`](slides/backprop_0923.pptx) [`HW1`](slides/HW1.pdf) | [`.ipynb`](code/bp_and_gd.ipynb) | [`slido`](https://app.sli.do/event/oaHEDVAiaX6QKKuDD592XV) | |
| 4 | 最佳化方法：SGD, Momentum, RMSProp, Adam | [`.pdf`](slides/optimizers_0930.pdf) [`.pptx`](slides/optimizers_0930.pptx) | [`pytorch_basics`](./slides/pytorch_tutorial_0930.pdf) | [`slido`](https://app.sli.do/event/caGro2bFgqyS9Bizcw8wRQ) | |
| 5 | 常見損失函數介紹（含基礎資訊理論與機率統計） | [`.pdf`](slides/objectives_1007.pdf) [`.pptx`](slides/objectives_1007.pptx) | [`.ipynb`](code/pytorch_mnist.ipynb) | [`slido`](https://app.sli.do/event/o5TmrDLuPyVJ7TjhJi9pYB) | |
| 6 | 卷積神經網路 | [`.pdf`](slides/cnn_1015.pdf) [`.pptx`](slides/cnn_1015.pptx) [`HW2`](https://docs.google.com/presentation/d/15fBTHuPBqgZygtgtxnKHTHR0DXmO1GnI1UAp9g6S24k/edit?usp=sharing) | [`CNN`](./code/cnn_pytorch/) | [`slido`](https://app.sli.do/event/6p1icb7JSyKKirn6h72LJy) | [`CNN`](https://youtu.be/IgVCyVvLeiw?si=oE8kkuZrl58eL-t9)|
| 7 | 過擬合、正規化、模型訓練技巧、期末專案介紹 | [`.pdf`](slides/training_tips_1021.pdf) [`.pptx`](slides/training_tips_1021.pptx) | | [`slido`](https://app.sli.do/event/sLiCwUXp4tvmBiueTggqhJ) | |
| 8 | 自然語言處理：RNN 與序列建模 | [`.pdf`](slides/rnn_1028.pdf) [`.pptx`](slides/rnn_1028.pptx) | [`NLP_pytorch`](./code/NN_中文文本分類.ipynb) | [`slido`](https://app.sli.do/event/jNcLWvE9wkw5j64qvf9Fxd) | |
| 9 | 期中考 | | | | |
| 10 | 自注意力機制模型 | [`.pdf`](slides/transformers_1111.pdf) [`.pptx`](slides/transformers_1111.pptx) [`HW3`](https://docs.google.com/presentation/d/19WAjsrhFisa6OTKGrdg0MYbQKSt-F_rw6N4PT_Ai5l4/edit?usp=sharing) | [`HW3`](homework/hw3) | [`slido`](https://app.sli.do/event/uuJpcD24bAi7Qj7EzSgQCm) |  |
| 11 | Vision Transformers (ViT)、自監督式學習與預訓練模型 | [`pdf1`](slides/transformer2_1118.pdf) [`pptx1`](slides/transformer2_1118.pptx) [`pdf2`](slides/ssl_1118.pdf) [`pptx2`](slides/ssl_1118.pptx) | [`ViT`](./code/vit/) | [`slido`](https://app.sli.do/event/tfF7Lx44ZFAeR5kPTqWokA) | |
| 12 | 大型語言模型 | [`.pdf`](slides/llm_1125.pdf) [`.pptx`](slides/llm_1125.pptx) | | [`slido`](https://app.sli.do/event/sdJPcxfViRSJxuWxzaTU8e) | |
| 13 | 大模型時代如何有效率訓練模型？ | [`.pdf`](slides/peft_1202.pdf) [`.pptx`](slides/peft_1202.pptx) [`HW4`](https://docs.google.com/presentation/d/1KBQnvqwk-ymZa9Pybc9L7ON0FWbmnhNAef2nl2JtMa4/edit?usp=sharing) | [`lm_peft`](./code/lm_peft.ipynb) [`HW4`](./homework/HW4/) | [`slido`](https://app.sli.do/event/758XYnNn6S78rLciGC7zq8) | |
| 14 | 圖神經網路 | | | | |
| 15 | 小組實作成果報告 (1) | | | | |
| 16 | 小組實作成果報告 (2) | | | | |
