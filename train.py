import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader
from models.cnn3d import Simple3DCNN
from dataset import VideoDataset
import cv2
import numpy as np
import os


def ensure_sleeping_samples(root_dir='dataset'):
    """Ensure dataset/sleeping/ has static/idle reference clips if empty."""
    sleep_dir = os.path.join(root_dir, 'sleeping')
    os.makedirs(sleep_dir, exist_ok=True)
    existing = [f for f in os.listdir(sleep_dir) if f.endswith(('.mp4', '.avi'))]
    if existing:
        return

    # Extract still reference frames from existing videos + static background noise
    base_frames = []
    for cls in sorted(os.listdir(root_dir)):
        if cls == 'sleeping':
            continue
        cdir = os.path.join(root_dir, cls)
        if not os.path.isdir(cdir):
            continue
        for fn in os.listdir(cdir):
            if fn.endswith(('.mp4', '.avi')):
                cap = cv2.VideoCapture(os.path.join(cdir, fn))
                ret, frame = cap.read()
                cap.release()
                if ret:
                    base_frames.append(cv2.resize(frame, (112, 112)))
    if not base_frames:
        base_frames.append(np.full((112, 112, 3), 40, dtype=np.uint8))

    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    for idx, base in enumerate(base_frames[:3]):
        out_path = os.path.join(sleep_dir, f'idle_still_{idx}.mp4')
        writer = cv2.VideoWriter(out_path, fourcc, 15.0, (112, 112))
        for _ in range(32):
            noise = np.random.normal(0, 1.2, base.shape)
            frame = np.clip(base.astype(np.float32) + noise, 0, 255).astype(np.uint8)
            writer.write(frame)
        writer.release()


def train():
    # 1. Setup Data
    if not os.path.exists('dataset'):
        print("Error: 'dataset/' folder not found. Run 'python download_data.py' first.")
        return

    ensure_sleeping_samples('dataset')
    dataset = VideoDataset('dataset', clips_per_video=8, augment=True)
    if len(dataset) == 0:
        print("Error: No videos found in 'dataset/'. Please add videos to the class folders (walking, running, etc.).")
        return

    dataloader = DataLoader(dataset, batch_size=8, shuffle=True)
    num_classes = len(dataset.classes)
    print(f"Dataset classes ({num_classes}): {dataset.classes}, Total training clips/epoch: {len(dataset)}", flush=True)

    # 2. Setup Model
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model = Simple3DCNN(num_classes=num_classes).to(device)

    criterion = nn.CrossEntropyLoss()
    optimizer = optim.AdamW(model.parameters(), lr=0.002, weight_decay=1e-4)
    epochs = 15
    scheduler = optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=epochs)

    # 3. Training Loop
    print(f"Starting training on {device} for {epochs} epochs...", flush=True)

    for epoch in range(epochs):
        model.train()
        running_loss = 0.0
        correct = 0
        total = 0
        for videos, labels in dataloader:
            videos, labels = videos.to(device), labels.to(device)

            optimizer.zero_grad()
            outputs = model(videos)
            loss = criterion(outputs, labels)
            loss.backward()
            optimizer.step()

            running_loss += loss.item()
            preds = outputs.argmax(dim=1)
            correct += (preds == labels).sum().item()
            total += labels.size(0)

        scheduler.step()
        acc = 100.0 * correct / max(1, total)
        print(f"Epoch [{epoch+1}/{epochs}], Loss: {running_loss/len(dataloader):.4f}, Acc: {acc:.1f}%", flush=True)

    # 4. Save Model
    os.makedirs('outputs', exist_ok=True)
    torch.save(model.state_dict(), 'outputs/model_final.pth')
    print("Training complete. Model saved to outputs/model_final.pth")

if __name__ == "__main__":
    train()
