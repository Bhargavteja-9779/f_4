"""Predictors compared in E2/E3. Every model exposes fit(X_or_ids, y) / score(...)-> probability-like score."""
import os, numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

def make_sklearn(name, cfg, seed):
    if name == "rf_aacdpc":
        return RandomForestClassifier(n_estimators=cfg.get("n_estimators", 500), max_features=cfg.get("max_features", "sqrt"),
                                      min_samples_leaf=cfg.get("min_samples_leaf", 1), class_weight="balanced", n_jobs=4, random_state=seed)
    if name == "svm_cksaap":
        return make_pipeline(StandardScaler(), SVC(C=cfg.get("C", 1.0), gamma=cfg.get("gamma", "scale"), class_weight="balanced", random_state=seed))
    if name in ("esm8m_lr", "esm35m_lr", "esm150m_lr", "esm650m_lr", "length_lr"):
        return make_pipeline(StandardScaler(), LogisticRegression(C=cfg.get("C", 1.0), class_weight="balanced", max_iter=5000))
    raise KeyError(name)

def sk_score(m, X):
    return m.decision_function(X) if hasattr(m, "decision_function") and not hasattr(m, "predict_proba") else (
        m.predict_proba(X)[:, 1] if hasattr(m, "predict_proba") else m.decision_function(X))

GRIDS_V1 = {  # equal budget: 8 configurations per learned method
 "rf_aacdpc": [dict(n_estimators=500, max_features=m, min_samples_leaf=l) for m in ("sqrt", 0.1, 0.3, "log2") for l in (1, 5)],
 "svm_cksaap": [dict(C=c, gamma=g) for c in (0.3, 1, 3, 10) for g in ("scale", 1e-4)],
 "esm8m_lr": [dict(C=c) for c in (1e-3, 3e-3, 1e-2, 3e-2, 0.1, 0.3, 1, 3)],
 "esm35m_lr": [dict(C=c) for c in (1e-3, 3e-3, 1e-2, 3e-2, 0.1, 0.3, 1, 3)],
 "length_lr": [dict(C=1.0)],
 "dpccnn": [dict(lr=1e-3, dropout=0.5)],  # deviation 2026-11-30: fixed config (compute)
}

class DPCCNN:
    """PyTorch re-implementation of the released PRGminer Phase I layer structure (read from its TFLite graph):
    Conv(k=4,128)-ReLU -> Conv(k=16,256)-ReLU -> Flatten -> Dense512-ReLU -> Dense256-ReLU -> Dense2 (softmax)."""
    def __init__(self, cfg, seed, max_epochs=10, patience=3, batch=64):
        self.cfg, self.seed, self.max_epochs, self.patience, self.batch = cfg, seed, max_epochs, patience, batch
    def _net(self):
        import torch.nn as nn
        d = self.cfg.get("dropout", 0.5)
        return nn.Sequential(nn.Conv1d(1, 128, 4), nn.ReLU(), nn.Conv1d(128, 256, 16), nn.ReLU(), nn.Flatten(),
                             nn.Dropout(d), nn.Linear(382 * 256, 512), nn.ReLU(), nn.Dropout(d), nn.Linear(512, 256), nn.ReLU(), nn.Linear(256, 2))
    def fit(self, X, y):
        import torch, torch.nn as nn
        torch.manual_seed(self.seed); torch.set_num_threads(4); rng = np.random.default_rng(self.seed)
        X = torch.tensor(X * 100.0, dtype=torch.float32).unsqueeze(1); y = torch.tensor(y, dtype=torch.long)
        idx = rng.permutation(len(y)); nv = max(1, len(y) // 10); va, tr = idx[:nv], idx[nv:]
        net = self._net(); w = torch.tensor([1.0, (y == 0).sum().item() / max((y == 1).sum().item(), 1)])
        opt = torch.optim.Adam(net.parameters(), lr=self.cfg.get("lr", 1e-3)); lossf = nn.CrossEntropyLoss(weight=w)
        best, bad, state = np.inf, 0, None
        for ep in range(self.max_epochs):
            net.train(); perm = rng.permutation(tr)
            for s in range(0, len(perm), self.batch):
                b = perm[s:s + self.batch]; opt.zero_grad(); l = lossf(net(X[b]), y[b]); l.backward(); opt.step()
            net.eval()
            with torch.no_grad(): vl = lossf(net(X[va]), y[va]).item()
            if vl < best - 1e-4: best, bad, state = vl, 0, {k: v.clone() for k, v in net.state_dict().items()}
            else:
                bad += 1
                if bad >= self.patience: break
        net.load_state_dict(state); self.net = net; self.epochs = ep + 1; return self
    def score(self, X):
        import torch
        with torch.no_grad():
            out = []
            for s in range(0, len(X), 512):
                xb = torch.tensor(X[s:s + 512] * 100.0, dtype=torch.float32).unsqueeze(1)
                out.append(torch.softmax(self.net(xb), 1)[:, 1].numpy())
        return np.concatenate(out)

GRIDS = {  # v2 nested grids (PREREGISTRATION amendment A3)
 "rf_aacdpc": [dict(n_estimators=500, max_features=m, min_samples_leaf=l) for m in ("sqrt", 0.1) for l in (1, 5)],
 "svm_cksaap": [dict(C=c, gamma=g) for c in (1, 10) for g in ("scale", 1e-4)],
 "esm8m_lr": [dict(C=c) for c in (1e-3, 1e-2, 1e-1, 1)],
 "esm35m_lr": [dict(C=c) for c in (1e-3, 1e-2, 1e-1, 1)],
 "esm150m_lr": [dict(C=c) for c in (1e-3, 1e-2, 1e-1, 1)],   # A10, same grid
 "esm650m_lr": [dict(C=c) for c in (1e-3, 1e-2, 1e-1, 1)],
 "length_lr": [dict(C=1.0)],
}
