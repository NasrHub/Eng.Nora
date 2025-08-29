import pandas as pd
from mlxtend.frequent_patterns import apriori, association_rules
from mlxtend.preprocessing import TransactionEncoder

transactions = [
    ['milk', 'bread', 'nuts'],
    ['milk', 'bread'],
    ['milk', 'apple'],
    ['bread', 'butter'],
    ['milk', 'bread', 'butter']
]

encoder = TransactionEncoder()
matrix = encoder.fit_transform(transactions)

data = pd.DataFrame(matrix, columns=encoder.columns_)

patterns = apriori(data, min_support=0.4, use_colnames=True)

assoc = association_rules(patterns, metric="confidence", min_threshold=0.6)

print("Frequent Patterns:\n", patterns)
print("\nAssociation Rules:\n", assoc)
