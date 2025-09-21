## Personal Finance Tracker

import json
import os
from datetime import datetime
import pandas as pd
import matplotlib.pyplot as plt

class expenses:
    def __init__ (self):
        self.income={}
        self.expence={}
        self.load_data()

    def save_data(self):
        with open("random_income.json", "w") as f:
            json.dump(self.income, f , indent=4)
        with open("spendings.json", "w") as f:
            json.dump(self.expence, f , indent=4)

    def load_data(self):
        if os.path.exists("random_income.json"):
            with open("random_income.json", "r") as f:
                self.income = json.load(f)
        if os.path.exists("spendings.json"):
            with open("spendings.json", "r") as f:
                self.expence = json.load(f)

    def income_add_spend(self):
        choice = input("Enter your type('income'/'spending'):")
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        match choice.lower():
            case "income":
                type_of_income = input("Enter the type of income: ")
                income = float(input("Enter the amount: "))
                self.income[type_of_income]= {
                                            'source': type_of_income,
                                            'income': income,  
                                            'date and time': now}
                print(f"Amount {self.income[type_of_income]['income']} add to category {type_of_income} on {now}")
                self.save_data()
                return True

            case "spending":
                type_of_spending = input("Enter where you spend: ")
                income = float(input("Enter the amount you spent: "))
                self.expence[type_of_spending] = {'source':type_of_income,
                                                  'amount': income,
                                                  'date and time': now}
                print(f"Amount {self.expence[type_of_spending]['amount']} add to category {type_of_spending} on {now}")
                self.save_data()
                return True

            case _:
                print("Please enter the given options only(income / spending)....")
                return False
            
    def check_balance(self):
        total_income = sum(entry ["income"] for entry in self.income.values())
        total_expence = sum(entry ["amount"] for entry in self.expence.values())
        net_balance = total_income - total_expence
        print("Total income: ", total_income)
        print("Total expence: ", total_expence)
        print("Net Balance: ", net_balance)

    def show_entries(self):
        print("income entries:")
        income_dataframe = pd.DataFrame.from_dict(self.income,orient='index')
        income_dataframe.index.name='credited for'
        print(income_dataframe)

        spending_df = pd.DataFrame.from_dict(self.expence, orient='index')
        spending_df.index.name = 'spended on'
        print(spending_df)

class calculations(expenses):
    def __init__(self):
        super().__init__()
       
    def weekly_income(self):
        with open("random_income.json","r") as f:
            income_data = json.load(f)

        weekly_income = pd.DataFrame.from_dict(income_data, orient='index')
        weekly_income['date and time'] = pd.to_datetime(weekly_income['date and time'])
        weekly_income.set_index('date and time',inplace=True)
        print(weekly_income.resample('W').sum())

    def monthly_income(self):
        with open("random_income.json","r") as f:
            income_data = json.load(f)

        monthly_income = pd.DataFrame.from_dict(income_data,orient='index')
        monthly_income['date and time'] = pd.to_datetime(monthly_income['date and time'])
        monthly_income.set_index('date and time', inplace=True)

        print(monthly_income.resample('ME').sum())

    def monthly_income_by_group(self):
        with open("random_income.json","r") as f:
            income_data = json.load(f)

        monthly_income = pd.DataFrame.from_dict(income_data,orient='index')
        monthly_income['date and time'] = pd.to_datetime(monthly_income['date and time'])
        monthly_income.set_index('date and time', inplace=True)

        grouped = (monthly_income.groupby('source').resample('ME')['income'].sum().unstack(fill_value = 0))
        print(grouped)

    def weekly_spendings(self):
        with open("spendings.json", "r") as f:
            spending_data = json.load(f)

        df = pd.DataFrame.from_dict(spending_data, orient='index')
        df['date and time'] = pd.to_datetime(df['date and time'])
        df.set_index('date and time',inplace = True)
        weekly_spendings = df.resample('w').sum()
        print(weekly_spendings)

    def monthly_spending(self):
        with open("spendings.json","r") as f:
            spending_data = json.load(f)
        
        df = pd.DataFrame.from_dict(spending_data, orient='index')
        df['date and time'] = pd.to_datetime(df['date and time'])
        df.set_index('date and time', inplace=True)

        monthy_spendings = df.resample('ME').sum()
        print(monthy_spendings)

    def monthly_spending_by_group(self):
        with open("spendings.json","r") as f:
            spending_data = json.load(f)
        
        df = pd.DataFrame.from_dict(spending_data,orient='index')
        df['date and time'] = pd.to_datetime(df['date and time'])
        df.set_index('date and time', inplace=True)

        grouped_data = df.groupby('source').resample('ME')['amount'].sum().unstack(fill_value=0)
        print(grouped_data)        

class charts(expenses):
    def __init__(self):
        super().__init__()

    ## income and spending in bar chart
    def income_chart(self):
        with open("random_income.json","r") as f:
            income_data = json.load(f)
        
        df = pd.DataFrame.from_dict(income_data, orient='index')
        grouped = df.groupby("source")['income'].sum()
        plt.tight_layout()
        plt.xlabel('income type')
        plt.ylabel('amount')
        grouped.plot(kind='bar', title='income by categories')
        plt.show()

    def spending_chart(self):
        with open("spendings.json", "r") as f:
            spending_data = json.load(f)
        df = pd.DataFrame.from_dict(spending_data, orient='index')
        grouped = df.groupby("source")['amount'].sum()
        plt.tight_layout()
        plt.xlabel('spended on')
        plt.ylabel('amount')
        grouped.plot(kind = 'bar', title='spendings by categories')
        plt.show()

    ## income and spending in pie chart
    def income_pie(self):
        with open("random_income.json","r") as f:
            income_data = json.load(f)
        
        df = pd.DataFrame.from_dict(income_data, orient='index')
        grouped = df.groupby("source")['income'].sum()
        plt.tight_layout()
        plt.ylabel('')
        grouped.plot(kind = 'pie', autopct = "%1.1f%%", title = 'income by source')
        plt.show()

    def spending_pie(self):
        with open("spendings.json", "r") as f:
            spending_data = json.load(f)

        df = pd.DataFrame.from_dict(spending_data, orient='index')
        grouped = df.groupby("source")['amount'].sum()
        plt.tight_layout()
        plt.ylabel('')
        grouped.plot( kind = 'pie', autopct = "%1.1f%%", title= 'spending by category')
        plt.show()


    ## comparison chart in bar type
    def comparison(self):
        income_df = pd.DataFrame.from_dict(self.income, orient='index') if self.income else pd.DataFrame()
        spending_df = pd.DataFrame.from_dict(self.expence, orient='index') if self.expence else pd.DataFrame()

        total_income = sum(entry['income'] for entry in self.income.values()) if self.income else 0
        total_spending = sum(entry['amount'] for entry in self.expence.values()) if self.expence else 0
        net_balance = total_income - total_spending

        fig, axes = plt.subplots(1,3, figsize = (15,5))

        ## first chart
        if not income_df.empty and 'income' in income_df:
            with open("random_income.json","r") as f:
                income_data = json.load(f)
        
            df = pd.DataFrame.from_dict(income_data, orient='index')
            grouped = df.groupby("source")['income'].sum()
            grouped.plot(kind = 'bar', ax=axes[0], color = 'lightgreen', title = 'income by source')
            
            axes[0].set_title('incomes')
            axes[0].set_xlabel('category')
            axes[0].set_ylabel('amount')

        else:
            axes[0].text(0.5,0.5, 'no income added')
            axes[0].axis('off')

        ## second chart
        if not spending_df.empty and 'amount' in spending_df:
            with open("spendings.json", "r") as f:
                spending_data = json.load(f)
            df = pd.DataFrame.from_dict(spending_data, orient='index')
            grouped = df.groupby('source')['amount'].sum()
            grouped.plot(kind='bar', ax=axes[1], color = 'skyblue')
            axes[1].set_title('spendings')
            axes[1].set_xlabel('category')
            axes[1].set_ylabel('amount')


        else:
            axes[1].text(0.5,0.5,'no spending added')
            axes[1].axis('off')

        ## third chart

        category = ['total income', 'total spendings', 'net balance']
        amount = [total_income, total_spending, net_balance]
        color = ['skyblue', 'green', 'purple' if net_balance> 0  else 'red']
        axes[2].bar(category,amount, color = color, edgecolor= 'black')
        axes[2].set_title('comparison')

        ## final 
        plt.tight_layout()
        plt.show()
def main():
    chart = charts()
    expense = expenses()
    calculation = calculations()
    while True:
            print("*"*50)
            print(".........Welcome to personal finance tracker........")
            print("Choose:")
            print("""\t 1. for add income or spending.
                2. for check the balance.
                3. for all entries.
                4. for income chart
                5. for spending chart
                6. for income pie chart
                7. for spending pie chart
                8. for overall view
                9. for weekly income pattern
                10. for monthly income pattern 
                11. for monthly income by group
                12. for weekly spendings
                13. for monthly spendings
                14. for grouped_monthly_spendings
                15. for exit """)
            print("*"*50)
            print("\n")
            
            try:   
                choice = int(input("Enter your choice: ").strip())
                if choice not in range(1,16):
                    print("Please enter correct choice(1-15): ")
                    continue
            
                match choice:
                    case 1:
                        expense.income_add_spend()
                    case 2:
                        expense.check_balance()
                    case 3:
                        expense.show_entries()
                    case 4:
                        chart.income_chart()
                    case 5:
                        chart.spending_chart()
                    case 6:
                        chart.income_pie()
                    case 7:
                        chart.spending_pie()
                    case 8:
                        chart.comparison()
                    case 9:
                        calculation.weekly_income()
                    case 10:
                        calculation.monthly_income()
                    case 11:
                        calculation.monthly_income_by_group()
                    case 12:
                        calculation.weekly_spendings()
                    case 13:
                        calculation.monthly_spending()
                    case 14:
                        calculation.monthly_spending_by_group()
                    case 15:
                        print("Thanks for using personal finance manager")
                        break
            except ValueError:
                print("Please enter the integer value only.")
                continue
            except Exception as e:
                print(f"An error occured: {e}")    
                continue       

if __name__ == "__main__":
    main()