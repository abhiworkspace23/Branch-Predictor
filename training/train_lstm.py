import torch
import torch.nn as nn

def train_lstm(model, X_train, y_train, epochs=20):
    optimizer = torch.optim.Adam(model.parameters(), lr=1e-3)
    criterion = nn.BCELoss()

    Xt = torch.FloatTensor(X_train)
    yt = torch.FloatTensor(y_train)

    for epoch in range(epochs):
        model.train()
        pred = model(Xt)
        loss = criterion(pred, yt)

        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

    return model