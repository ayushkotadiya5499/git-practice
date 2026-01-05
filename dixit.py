from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import pandas as pd 
import seaborn as sns
# Load dataset

sns.load_dataset('iris')
data = sns.load_dataset('iris') 