import pandas as pd



class expense_manager:
    def __init__(self, file_path):
        self.file_path = file_path
        self.df = None
        self.csv_file = file_path       
    def load_data(self):
        """Load CSV into a DataFrame."""
        self.df = pd.read_csv(self.csv_file)

    def check_loaded(self):
        if self.df is None:
            raise ValueError("Data not loaded. Please load data first.")

    def total_expenses(self):
        self.check_loaded()
        return self.df['Amount'].sum()

    def expenses_by_category(self, category=None):
        """Return expenses grouped by category or sum for a single category.

        If `category` is provided, returns the total for that category (float).
        Otherwise returns a Series of totals per category.
        """
        self.check_loaded()
        grouped = self.df.groupby('Category')['Amount'].sum()
        if category is None:
            return grouped
        return grouped.get(category, 0.0)

    def summary(self):
        self.check_loaded()
        print("summary of expenses\n")
        print(f"Total Expenses: R${self.total_expenses():.2f}\n")
        print("Expenses by Category:")
        print(self.expenses_by_category())

if __name__ == "__main__":
    manager = expense_manager('expenses.csv')
    manager.load_data()
    manager.summary()