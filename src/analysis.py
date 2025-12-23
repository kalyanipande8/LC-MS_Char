import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

def load_data(filepath):
    return pd.read_csv(filepath)

def plot_mass_distribution(df, output_path=None):
    plt.figure(figsize=(10, 6))
    sns.histplot(df['Observed_Mass_Da'], kde=True, bins=30)
    plt.title('Distribution of Observed Intact Masses')
    plt.xlabel('Mass (Da)')
    plt.ylabel('Count')
    if output_path:
        plt.savefig(output_path)
    else:
        plt.show()
    plt.close()

def plot_ptm_heatmap(df, output_path=None):
    ptm_cols = ['Phosphorylation_Pct', 'Acetylation_Pct', 'Deamidation_Pct']
    plt.figure(figsize=(8, 6))
    sns.heatmap(df[ptm_cols].corr(), annot=True, cmap='coolwarm', vmin=-1, vmax=1)
    plt.title('Correlation of PTMs')
    if output_path:
        plt.savefig(output_path)
    else:
        plt.show()
    plt.close()

def assess_quality(df, mass_tolerance_ppm=100):
    """
    Assess quality based on mass error.
    """
    df['Pass_Quality_QC'] = df['Mass_Error_ppm'].abs() < mass_tolerance_ppm
    return df['Pass_Quality_QC'].value_counts()
