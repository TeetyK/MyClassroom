import pandas as pd
import os
from dotenv import load_dotenv
load_dotenv()

df = pd.DataFrame()
df["FACEBOOK_ID"] = [os.getenv("FACEBOOK_EMAIL")]
df["FACEBOOK_PW"] = [os.getenv("FACEBOOK_PASSWORD")]

print(df)