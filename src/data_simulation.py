import pandas as pd
import numpy as np

def generate_mock_data(num_samples=850):
    """
    Generates a mock dataset for AAV capsid LC-MS analysis.
    """
    np.random.seed(42)
    
    sample_ids = [f"AAV_Sample_{i:03d}" for i in range(1, num_samples + 1)]
    
    # Simulate Intact Mass (Da) - theoretical mass around 60kDa for VP3, for example
    # Adding some variation
    theoretical_mass = 59800
    observed_masses = np.random.normal(loc=theoretical_mass, scale=5, size=num_samples)
    
    # Simulate PTMs (e.g., Phosphorylation, Acetylation, Deamidation)
    # Represented as % occupancy or intensity ratio
    phosphorylation = np.random.beta(2, 10, size=num_samples) * 100 # Skewed towards low %
    acetylation = np.random.normal(loc=95, scale=2, size=num_samples) # High occupancy (N-term)
    deamidation = np.random.beta(1, 5, size=num_samples) * 100
    
    # Viral Vector Quality Attribute: % Full Capsids (mock metric derived from other data usually, but included here)
    percent_full = np.random.uniform(80, 99, size=num_samples)
    
    data = {
        'Sample_ID': sample_ids,
        'Observed_Mass_Da': observed_masses,
        'Mass_Error_ppm': ((observed_masses - theoretical_mass) / theoretical_mass) * 1e6,
        'Phosphorylation_Pct': phosphorylation,
        'Acetylation_Pct': acetylation,
        'Deamidation_Pct': deamidation,
        'Percent_Full_Capsids': percent_full
    }
    
    df = pd.DataFrame(data)
    return df

if __name__ == "__main__":
    df = generate_mock_data()
    output_path = "../data/raw/mock_aav_data.csv"
    # Ensure directory exists relative to script execution or use absolute path logic
    # For simplicity in this environment, assuming run from root or src
    import os
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"Mock data generated at {output_path}")
