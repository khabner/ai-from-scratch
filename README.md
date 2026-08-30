# AI From Scratch

Four labs from the Artificial Intelligence Systems course at ITMO University (programme 09.03.01),
covering both halves of the field: symbolic AI with Prolog, and statistical learning implemented
without a machine-learning library.

Nothing here calls `sklearn` to do the work. It appears once, as a reference to check the
from-scratch implementations against.

| Lab | Subject |
|---|---|
| [`lab_0`](lab_0) | Prolog fundamentals and an OWL ontology |
| [`lab_1`](lab_1) | A natural-language front-end over a Prolog knowledge base |
| [`lab_2`](lab_2) | Linear regression and k-NN, written from scratch |
| [`lab_3`](lab_3) | A C4.5 decision tree, written from scratch |

## lab_1 — asking a knowledge base questions in Russian

The knowledge base ([`lab_1.pl`](lab_1/lab_1.pl)) models the world of *Cult of the Lamb*:
characters, followers, bosses with hit points, weapons and their damage types, resources, buildings
and the rules connecting them — who may be sacrificed, who can be healed, what a building costs,
who wins a fight.

On top of it sits a small natural-language layer. Each supported question is a regular expression
paired with a handler class in [`methods/`](lab_1/methods) that turns the captured groups into a
Prolog goal and interprets the result:

```
Можно ли принести в жертву последователя zebra?      -> can_sacrifice(lamb, zebra)
Кто из злодеев имеет здоровье меньше 30?             -> badguy(B, H), H < 30
```

Queries run against a live SWI-Prolog process through `swiplserver`, so the inference is real
Prolog resolution rather than a lookup table.

## lab_2 — regression and k-NN

- [`linear_regression.py`](lab_2/linear_regression.py) — ordinary least squares by the normal
  equation, solved as a matrix operation rather than by gradient descent.
- [`knn.py`](lab_2/knn.py) — k-nearest neighbours with distance-based voting.
- [`metrics.py`](lab_2/metrics.py) — R², MSE, MAE, RMSE, MAPE, log-loss, confusion matrix,
  precision, recall, F1 and accuracy, all written out rather than imported.

Applied to the Wine and California-housing datasets in the notebooks;
[`REPORT.md`](lab_2/REPORT.md) is the write-up, with the derivations.

## lab_3 — a C4.5 decision tree

[`decision_tree.py`](lab_3/utils/decision_tree.py) builds a tree by splitting on the feature with
the highest information gain, computing entropy at each node and recursing until the labels are
pure, the depth limit is hit, or the features run out. Nodes carry class probabilities as well as a
label, so `predict_proba` is available alongside `predict`, and `paint_tree` renders the structure
with matplotlib. Evaluated on the Titanic dataset.

## Verified

Each implementation was run and checked:

| | Result |
|---|---|
| Linear regression | R² **0.9844** on a held-out split — identical to scikit-learn's `LinearRegression` to four decimals |
| k-NN (k=5) | accuracy **0.9333**, F1 **0.9367** |
| C4.5 tree (depth 5) | **76.2 %** on held-out Titanic, against a **59.2 %** majority-class baseline |
| Prolog knowledge base | consults cleanly; `can_sacrifice(lamb, zebra)` resolves true, and bosses filter correctly by hit points |

## Running it

```sh
pip install -r requirements.txt

python lab_2/…            # or open the notebooks in lab_2 and lab_3
python lab_1/main.py      # needs SWI-Prolog installed and on PATH
```

`lab_1` resolves its knowledge base relative to its own directory, so it runs from anywhere.
