import pandas as pd
import matplotlib.pyplot as plt
import os

data_dir = os.getcwd() + "\data"
print(data_dir)


data = pd.read_csv(f"{data_dir}\WorldBankData_ALB_US.csv", skiprows = 4)
print(data.columns)

gdp_growth = data[data["Indicator Code"] == "NY.GDP.MKTP.KD.ZG"]
no_nulls_in_gdp_growth = gdp_growth.columns[~gdp_growth.isnull().any()]
gdp_growth_final = gdp_growth[no_nulls_in_gdp_growth]
print(gdp_growth_final)
print(gdp_growth_final.columns[4:])



#%%

figure, ax = plt.subplots(figsize=(6,4))
ax.plot(gdp_growth_final.columns[4:], gdp_growth_final[gdp_growth_final["Country Code"] == "ALB"].iloc[0, 4:], color = "red")
ax.plot(gdp_growth_final.columns[4:], gdp_growth_final[gdp_growth_final["Country Code"] == "USA"].iloc[0,4:], color= "blue")
ax.set_title("GDP Growth % by each Year")
ax.set_xlabel("Year")
ax.set_ylabel("GDP Growth %")
ax.legend(["Albania","USA"], loc = "lower right")
ax.tick_params(axis = "x",rotation = 60)
ax.set_xticks(ax.get_xticks()[::4])
figure.tight_layout()

#%%

unemployment_rate_youth = data[data["Indicator Code"] == "SL.UEM.1524.NE.ZS"]
no_nulls_in_unemployment_rate_youth = unemployment_rate_youth.columns[~unemployment_rate_youth.isnull().any()]
unemployment_rate_youth_final = unemployment_rate_youth[no_nulls_in_unemployment_rate_youth]
print(unemployment_rate_youth_final)
print(unemployment_rate_youth_final.columns[4:])


#%%
figure2,ax2 = plt.subplots(figsize = (6,4))
ax2.plot(unemployment_rate_youth_final.columns[4:], unemployment_rate_youth_final[unemployment_rate_youth_final["Country Code"] == "ALB"].iloc[0, 4:], color = "red")
ax2.plot(unemployment_rate_youth_final.columns[4:], unemployment_rate_youth_final[unemployment_rate_youth_final["Country Code"] == "USA"].iloc[0, 4:], color = "blue")
ax2.set_title("Unemployment % for youth (15-24) each year")
ax2.set_xlabel("Year")
ax2.set_ylabel("Unemployment % youth")
ax2.legend(["Albania", "USA"], loc = "lower right")
ax2.tick_params(axis = "x", rotation = 60)
ax2.set_xticks(ax2.get_xticks()[::2])
figure2.tight_layout()
#%%


labor_force_with_education = data[data["Indicator Code"] =="SL.TLF.ADVN.ZS"]
no_nulls_in_labor_force_with_education = labor_force_with_education.columns[~labor_force_with_education.isnull().any()]
labor_force_with_education_final = labor_force_with_education[no_nulls_in_labor_force_with_education]
print(labor_force_with_education_final)
print(labor_force_with_education_final.columns[4:])


#%%
figure3, ax3 = plt.subplots(figsize = (6,4))
ax3.plot(labor_force_with_education_final.columns[4:], labor_force_with_education_final[labor_force_with_education_final["Country Code"] == "ALB"].iloc[0, 4:], color="red")
ax3.plot(labor_force_with_education_final.columns[4:], labor_force_with_education_final[labor_force_with_education_final["Country Code"] == "USA"].iloc[0, 4:], color="blue")
ax3.set_title("Labor force % of the entire working population with advanced education for each year")
ax3.set_xlabel("Year")
ax3.set_ylabel("Labor force %")
ax3.legend(["Albania","USA"], loc = "lower right")
ax3.tick_params(axis = "x", rotation = 60)
ax3.set_xticks(ax3.get_xticks()[::2])
figure3.tight_layout()

#%%



unemployment_rate_with_advanced_edu = data[data["Indicator Code"] =="SL.UEM.ADVN.ZS"]
no_nulls_in_unemployment_with_advanced_edu = unemployment_rate_with_advanced_edu.columns[~unemployment_rate_with_advanced_edu.isnull().any()]
unemployment_rate_with_advanced_edu_final = unemployment_rate_with_advanced_edu[no_nulls_in_unemployment_with_advanced_edu]
print(unemployment_rate_with_advanced_edu_final)

#%%
figure4, ax4 = plt.subplots(figsize = (6,4))
ax4.bar(unemployment_rate_with_advanced_edu_final.columns[4:], unemployment_rate_with_advanced_edu_final[unemployment_rate_with_advanced_edu_final["Country Code"] == "ALB"].iloc[0, 4:], color = "red")
ax4.bar(unemployment_rate_with_advanced_edu_final.columns[4:], unemployment_rate_with_advanced_edu_final[unemployment_rate_with_advanced_edu_final["Country Code"] == "USA"].iloc[0, 4:], color = "blue")
ax4.set_title("Unemployment % of population with advanced educaction for each year")
ax4.set_xlabel("Year")
ax4.set_ylabel("Unemploymnet % of population with adnvaced education")
ax4.legend(["Albania","USA"], loc = "upper right")
ax4.tick_params(axis = "x", rotation = 60)
ax4.set_xticks(ax4.get_xticks()[::2])
figure4.tight_layout()

#%%
