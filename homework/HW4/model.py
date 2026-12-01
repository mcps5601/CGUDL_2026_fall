import torch.nn as nn


class CustomViTClassifier(nn.Module):
    """
    以 Hugging Face 的 `ViTModel` (不含分類層的 backbone) 為基礎，
    自己接上一層線性分類層 (classifier)。
    """
    def __init__(self, vit_model, num_labels=2):
        super().__init__()
        self.vit = vit_model
        self.config = self.vit.config
        self.classifier = nn.Linear(self.vit.config.hidden_size, num_labels)

    def forward(self, pixel_values):
        # 只接受 pixel_values，不接收 labels，loss 由外部的 training loop 計算
        # pixel_values 的 shape: (batch_size, 3, height, width)

        # TODO1: 完成 forward
        #   1. 把 pixel_values 送進 `self.vit`
        #   2. 從輸出的 `last_hidden_state` (batch_size, 1 + num_patches, hidden_size)
        #      取出 [CLS] token (第 0 個位置) 的向量
        #   3. 把 [CLS] 向量送進 `self.classifier`，得到 logits (batch_size, num_labels)
        # 注意：請不要使用 `pooler_output`。
        #   這個 checkpoint 沒有 pooler 的權重，所以 notebook 載入 ViTModel 時沒有建立 pooler。
        # Write your code here
        return logits
