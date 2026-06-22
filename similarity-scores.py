# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

from sklearn.preprocessing import StandardScaler
from sklearn.metrics.pairwise import euclidean_distances
import pandas as pd

# # 1. Isolate the numeric stats you want to compare
# bart0 = pd.read_excel('bartovik\\1 outputs\\torvik cleaned.xlsx')
# bart1= bart0[bart0['stats_yr'] >= 2010]
# bart2 = bart1.iloc[:, 10:]

# #data has nulls
# nulls_by_col = bart2.isnull().sum(); print(nulls_by_col)
# #only rm 3pt_pct, many 0/0
# cols_to_rm  = nulls_by_col[nulls_by_col>2]; print(cols_to_rm)
# bart3=bart2.drop(columns=cols_to_rm.index, errors='ignore')
# #then rm the 2-3 low picks where they had null FT or far2pt
# bart4 = bart3.dropna()

# # 2. Scale the data so that all stats have an equal weight
# scaler = StandardScaler()
# scaled_data = scaler.fit_transform(bart4)

# # 3. Calculate distance matrix between all records
# dist_matrix = euclidean_distances(scaled_data, scaled_data)


## same but including the 2026 players:    
bart0 = pd.read_excel('bartovik\\1 outputs\\torvik plus 26.xlsx')
bart1= bart0[bart0['stats_yr'] >= 2010]
bart2 = bart1.iloc[:, 10:]

#data has nulls
nulls_by_col = bart2.isnull().sum(); print(nulls_by_col)
#only rm 3pt_pct, many 0/0
cols_to_rm  = nulls_by_col[nulls_by_col>2]; print(cols_to_rm)
bart3=bart2.drop(columns=cols_to_rm.index, errors='ignore')
#then rm the 2-3 low picks where they had null FT or far2pt
bart4 = bart3.dropna()

# 2. Scale the data so that all stats have an equal weight
scaler = StandardScaler()
scaled_data = scaler.fit_transform(bart4)


# 3. Calculate distance matrix between all records
dist_matrix = euclidean_distances(scaled_data, scaled_data)
