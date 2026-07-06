import pandas as pd

class Power:
    def __init__(self):
        self.stat_values = {}
        self.anomolie_values = {}
        self.dataframe = None
        self.reportfile = None 

    def load_data(self):
        """ Load ther requested csv into the pandas library. Assign df to dataframe attribure """
        df = pd.read_csv("engineering_power_monitor_dataset.csv")
        self.dataframe = df
        
    def clean_data(self):
        """Remove all rows that contains sensor erors. Remove rows that contain impossible values"""
        self.dataframe = self.dataframe[self.dataframe["Event"] != "Sensor Error"]
        self.dataframe = self.dataframe[
            (self.dataframe["Voltage_V"]>= 0) & 
            (self.dataframe["Current_A"]>= 0) & 
            (self.dataframe["Power_W"]>= 0) & 
            (self.dataframe["Frequency_Hz"]>= 0) & 
            (self.dataframe["Energy_kWh"]>= 0) & 
            (self.dataframe["Temperature_C"]>= 0)
        ]
        
    def calculate_stats(self):
        """ Finds the avergaes,max value and min value of numeric column and puts the values into the
        stat_value attribute which is a 2D dictionary."""
        self.stat_values["averages", "max", "min"] = self.dataframe.mean(numeric_only= True), 
        self.dataframe.max(numeric_only = True),
        self.dataframe.min(numeric_only = True)
        
    def find_outliers(self):
        """Creates a data frame of anomolies/outlier values by removing rows where the event is normal. Additionally,
        uneeded collumns are dropped. """
        
        Outliers = self.dataframe[self.dataframe["Event"] != "Normal"]
        Outliers = Outliers.reset_index(drop = True)
        Outliers = Outliers.drop(columns = ["Voltage_V", "Current_A", "Power_W", "Frequency_Hz",
                 "Energy_kWh", "Temperature_C"])
        
        self.anomolie_values = Outliers

    def create_graphs(self):

        pass

    def summary_file(self):
        pass
    
K = Power()
K.load_data()
K.clean_data()
K.calculate_stats()
K.find_outliers()
K.create_graphs()
K.summary_file()

    