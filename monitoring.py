# import pandas as pd

# # THRESHOLD = 50
# THRESHOLD = 50

# def monitor(rate_df):
#     alerts = rate_df[rate_df["packets_per_sec"] > THRESHOLD].copy()
    
#     # Add severity
#     def classify(p):
#         if p > 200:
#             return "HIGH"
#         elif p > 100:
#             return "MEDIUM"
#         else:
#             return "LOW"
    
#     alerts["severity"] = alerts["packets_per_sec"].apply(classify)
    
#     return alerts



import pandas as pd

def monitor(rate_df):
    
    # Calculate dynamic threshold
    mean = rate_df["packets_per_sec"].mean()
    std = rate_df["packets_per_sec"].std()
    
    THRESHOLD = mean + (2 * std)   # you can tune multiplier
    
    print(f"Dynamic Threshold: {THRESHOLD:.2f}")
    
    # Detect alerts
    alerts = rate_df[rate_df["packets_per_sec"] > THRESHOLD].copy()
    
    # Severity classification
    def classify(p):
        if p > THRESHOLD * 2:
            return "HIGH"
        elif p > THRESHOLD * 1.5:
            return "MEDIUM"
        else:
            return "LOW"
    
    alerts["severity"] = alerts["packets_per_sec"].apply(classify)
    
    return alerts