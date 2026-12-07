import os
import cv2
import torch
import numpy as np
from torch.utils.data import Dataset

class VideoDataset(Dataset):
    def __init__(self, root_dir, num_frames=16, transform=None, clips_per_video=1, augment=False):
        self.root_dir = root_dir
        self.num_frames = num_frames
        self.transform = transform
        self.clips_per_video = max(1, clips_per_video)
        self.augment = augment
        self.classes = sorted([
            d for d in os.listdir(root_dir)
            if os.path.isdir(os.path.join(root_dir, d))
        ])
        self.class_to_idx = {cls: i for i, cls in enumerate(self.classes)}

        self._video_cache = {}
        self.samples = []
        for cls in self.classes:
            cls_dir = os.path.join(root_dir, cls)
            for vid_name in sorted(os.listdir(cls_dir)):
                if vid_name.endswith(('.mp4', '.avi')):
                    vpath = os.path.join(cls_dir, vid_name)
                    for clip_idx in range(self.clips_per_video):
                        self.samples.append((vpath, self.class_to_idx[cls], clip_idx))

    def __len__(self):
        return len(self.samples)

    def _load_all_frames(self, video_path):
        if video_path in self._video_cache:
            return self._video_cache[video_path]
        cap = cv2.VideoCapture(video_path)
        frames = []
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            frame = cv2.resize(frame, (112, 112))
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            frames.append(frame)
        cap.release()
        if not frames:
            frames = [np.zeros((112, 112, 3), dtype=np.uint8)]
        arr = np.array(frames, dtype=np.uint8)
        self._video_cache[video_path] = arr
        return arr

    def _extract_frames(self, video_path, clip_idx=0):
        all_frames = self._load_all_frames(video_path)
        v_len = len(all_frames)

        if self.clips_per_video == 1 or v_len <= self.num_frames:
            if v_len < self.num_frames:
                indices = np.arange(v_len)
            else:
                indices = np.linspace(0, v_len - 1, self.num_frames, dtype=int)
        else:
            # Slice overlapping temporal windows across the video
            win_len = min(v_len, max(self.num_frames * 2, v_len // max(1, self.clips_per_video // 2)))
            max_start = max(0, v_len - win_len)
            start = int((clip_idx / max(1, self.clips_per_video - 1)) * max_start)
            end = min(v_len - 1, start + win_len - 1)
            indices = np.linspace(start, end, self.num_frames, dtype=int)

        frames = list(all_frames[indices])

        # Padding if needed
        while len(frames) < self.num_frames:
            frames.append(frames[-1].copy() if frames else np.zeros((112, 112, 3), dtype=np.uint8))

        frames = np.array(frames, dtype=np.float32)

        if self.augment:
            if np.random.rand() < 0.5:
                frames = frames[:, :, ::-1, :].copy()
            alpha = np.random.uniform(0.82, 1.18)
            beta = np.random.uniform(-12.0, 12.0)
            frames = np.clip(frames * alpha + beta, 0.0, 255.0)

        # Convert to tensor: (Frames, H, W, C) -> (C, Frames, H, W)
        video_tensor = torch.from_numpy(frames).permute(3, 0, 1, 2).float() / 255.0
        return video_tensor

    def __getitem__(self, idx):
        video_path, label, clip_idx = self.samples[idx]
        video_tensor = self._extract_frames(video_path, clip_idx)
        return video_tensor, label

if __name__ == "__main__":
    # Test dataset
    if os.path.exists('dataset'):
        ds = VideoDataset('dataset')
        if len(ds) > 0:
            v, l = ds[0]
            print(f"Video shape: {v.shape}, Label: {l}")
        else:
            print("Dataset empty. Run download_data.py first.")
