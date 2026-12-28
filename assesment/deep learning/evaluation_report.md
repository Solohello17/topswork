# Model Evaluation Report
## Fashion-Forward: Automated Inventory Categorization System

## Problem
Manual tagging of products in an e-commerce warehouse causes errors. The goal is to classify a
product image into one of 10 categories.

## Data
Fashion MNIST: 28x28 grayscale images. 50,000 for training, 10,000 for validation and 10,000 for
testing. Pixels were scaled to 0-1.

## Results (10 epochs)

| Model | Training accuracy | Validation accuracy | Test accuracy | Test loss |
|---|---|---|---|---|
| ANN | 91.4% | 87.9% | 87.3% | 0.374 |
| CNN | 90.7% | 91.0% | 90.6% | 0.258 |

![Accuracy and loss](outputs/accuracy_loss.png)

## Overfitting
- **ANN:** mild overfitting. Training accuracy is about 3.5 points above validation accuracy, and
  validation loss rose in the last two epochs.
- **CNN:** no sign of overfitting. Validation accuracy is not below training accuracy. Dropout is
  active only during training, which lowers the training score.

## Confusion matrix (CNN)
![Confusion matrix](outputs/confusion_matrix.png)

- Best classes: Trouser (F1 0.986), Sandal (0.981) and Bag (0.975).
- Weakest class: **Shirt** (F1 0.699, recall 62.6%). Of 1,000 shirts, 150 were predicted as
  T-shirt/top, 100 as Pullover and 85 as Coat. These items look alike at 28x28 pixels.

## Recommendation for the warehouse
Do not fully automate yet. About 9 in 100 test images were wrong. Accept confident predictions
automatically and send low-confidence ones, mainly upper-body clothing, to a person. The confidence
limit still has to be chosen and tested.

## Limitations
- The images are small, grayscale and centred. Real warehouse photos are not, so accuracy would
  probably be lower.
- Only one run with one random seed was done.

## Next steps
More training with early stopping, data augmentation, and testing on real product photos.
