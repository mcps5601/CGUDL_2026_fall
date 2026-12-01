import torch
from torch.utils.data import Dataset
from tqdm import tqdm
from transformers import AutoModelForImageClassification
from sklearn.metrics import f1_score


def load_HF_model(model_name, num_labels=2):
    """載入 Hugging Face 已經包好分類層的模型 (MODEL_TYPE = "HF")"""
    model = AutoModelForImageClassification.from_pretrained(
        model_name,
        num_labels=num_labels,  # PneumoniaMNIST is a binary classification
        ignore_mismatched_sizes=True,  # 原本的分類層是 1000 類，換成 2 類需要重新初始化
        problem_type="single_label_classification",  # 指定問題類型為單標籤分類
    )
    return model


def get_logits(model, pixel_values, model_type):
    """HF 的模型回傳一個物件 (logits 在 `.logits`)，custom 模型直接回傳 logits"""
    if model_type == "HF":
        return model(pixel_values=pixel_values).logits
    return model(pixel_values=pixel_values)


def do_test(dataloader, model, model_type, loss_fn, device, desc="validation"):
    """
    在 dataloader 上評估模型，回傳 {"loss", "accuracy", "f1"}。
    F1 為 macro F1 (兩個類別的 F1 取平均)。
    """
    model.eval()

    preds, gts = [], []
    total_loss = 0.0

    with torch.no_grad():
        for pixel_values, labels in tqdm(dataloader, desc=desc):
            pixel_values = pixel_values.to(device)
            # MedMNIST 的 labels shape 是 (batch_size, 1)，CrossEntropyLoss 需要 (batch_size,)
            # 這裡用 view(-1) 而不是 squeeze()：batch 只剩 1 筆時 squeeze() 會把 batch 維度也拿掉
            labels = labels.view(-1).to(device)

            logits = get_logits(model, pixel_values, model_type)
            loss = loss_fn(logits, labels)
            total_loss += loss.item() * labels.size(0)

            preds.append(logits.argmax(dim=-1).cpu())
            gts.append(labels.cpu())

    preds = torch.cat(preds)
    gts = torch.cat(gts)

    results = {
        "loss": total_loss / len(gts),
        "accuracy": (preds == gts).float().mean().item(),
        "f1": f1_score(gts.numpy(), preds.numpy(), average="macro"),
    }
    print(f"[{desc}] loss: {results['loss']:.4f} | accuracy: {results['accuracy']:.4f} | macro F1: {results['f1']:.4f}")
    return results


class DictDataset(Dataset):
    """
    (Bonus 用) Hugging Face `Trainer` 需要每筆資料是 dict，
    這個 wrapper 把 MedMNIST 的 (image, label) 轉成 {"pixel_values": ..., "labels": ...}。
    """
    def __init__(self, dataset):
        self.dataset = dataset

    def __len__(self):
        return len(self.dataset)

    def __getitem__(self, idx):
        image, label = self.dataset[idx]
        return {"pixel_values": image, "labels": int(label[0])}
