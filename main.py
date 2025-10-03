import simfin as sf
import pandas as pd

#sf.set_api_key('915f3444d218457db8f899364eea30a8')
sf.set_api_key('JKxFKoyHNRt3JGVjD6Tp1FGy2LMejBDd')
sf.set_data_dir('/Users/bricechevillard/PycharmProjects/DS_T/simfin_data')

#us_ann_cf = sf.load_income(variant = 'quarterly', market = 'us').reset_index()
#us_ann_cf = sf.load_income(variant = 'annual', market = 'us').reset_index()

#print(us_ann_cf.info())

balance_sheet_df = pd.read_csv('balance_sheet.csv')
print(balance_sheet_df.head(15))

income_df = pd.read_csv('income_statement.csv')
print(income_df.head(15))

cashflow_df = pd.read_csv('cashflow_statement.csv')
print(cashflow_df.head(15))

company_info_df = pd.read_csv('companies_information.csv')
print(company_info_df.head(15))

industries_info_df = pd.read_csv('industries_information.csv')
print(industries_info_df.head(15))
# See PyCharm help at https://www.jetbrains.com/help/pycharm/
