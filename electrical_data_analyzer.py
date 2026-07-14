import pandas as pd
import matplotlib.pyplot as plt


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
        self.stat_values["averages"] = self.dataframe.mean(numeric_only= True)
        self.stat_values["max"] = self.dataframe.max(numeric_only = True),
        self.stat_values["min"] = self.dataframe.min(numeric_only = True)
        
    def find_outliers(self):
        """Creates a data frame of anomolies/outlier values by removing rows where the event is normal. Additionally,
        uneeded collumns are dropped. """
        
        Outliers = self.dataframe[self.dataframe["Event"] != "Normal"]
        Outliers = Outliers.reset_index(drop = True)
        Outliers = Outliers.drop(columns = ["Voltage_V", "Current_A", "Power_W", "Frequency_Hz",
                 "Energy_kWh", "Temperature_C"])
        
        self.anomolie_values = Outliers

    def create_graphs(self):
        """creates subplots for the power, voltage and current graphs"""
        sampeled_data =  self.dataframe[self.dataframe.index % 150 == 0]
        x = sampeled_data.Timestamp
        volt = sampeled_data.Voltage_V
        power = sampeled_data.Power_W
        current = sampeled_data.Current_A
        
        figure,axes = plt.subplots(3,1)
        # voltage vs time subplot 
        axes[0].plot(x,volt)
        axes[0].tick_params(axis = "x", labelsize = 5)
        axes[0].set_xticks(x[::3])
        axes[0].set_title("Voltage vs Time", fontsize = 7)

        # Power vs time sublpot
        axes[1].plot(x,power)
        axes[1].tick_params(axis = "x", labelsize = 5)
        axes[1].set_xticks(x[::3])
        axes[1].set_title("Power vs Time", fontsize = 7)

        # current vs time subplot
        axes[2].plot(x,current)
        axes[2].tick_params(axis = "x", labelsize = 5)
        axes[2].set_xticks(x[::3])
        axes[2].set_title("Current vs Time", fontsize = 7)

        plt.show()
        plt.tight_layout()
        plt.close(figure)



    def summary_file(self):
        with open("summary.txt", "w") as file:
            file.write(self.anomolie_values.to_string())
            file.write("\n\n")
            file.write(str(self.stat_values))

K = Power()
K.load_data()
K.clean_data()
K.calculate_stats()
K.find_outliers()
K.create_graphs()
K.summary_file()

    