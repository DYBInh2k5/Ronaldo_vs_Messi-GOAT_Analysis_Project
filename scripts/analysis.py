import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

class GOATAnalysis:
    def __init__(self):
        self.data_dir = Path("data")
        self.ronaldo_stats = None
        self.messi_stats = None
        self.trophies = None
        
    def load_data(self):
        """Tải dữ liệu từ các file CSV"""
        self.ronaldo_stats = pd.read_csv(self.data_dir / "ronaldo_stats.csv")
        self.messi_stats = pd.read_csv(self.data_dir / "messi_stats.csv")
        self.trophies = pd.read_csv(self.data_dir / "trophies.csv")
        
    def career_summary(self):
        """Tóm tắt sự nghiệp của cả hai cầu thủ"""
        ronaldo_summary = {
            'Total Goals': self.ronaldo_stats['Goals'].sum(),
            'Total Assists': self.ronaldo_stats['Assists'].sum(),
            'Total Matches': self.ronaldo_stats['Matches'].sum(),
            'Goals per Game': self.ronaldo_stats['Goals'].sum() / self.ronaldo_stats['Matches'].sum(),
            'Assists per Game': self.ronaldo_stats['Assists'].sum() / self.ronaldo_stats['Matches'].sum(),
            'Peak Season Goals': self.ronaldo_stats['Goals'].max(),
            'Career Span': len(self.ronaldo_stats)
        }
        
        messi_summary = {
            'Total Goals': self.messi_stats['Goals'].sum(),
            'Total Assists': self.messi_stats['Assists'].sum(),
            'Total Matches': self.messi_stats['Matches'].sum(),
            'Goals per Game': self.messi_stats['Goals'].sum() / self.messi_stats['Matches'].sum(),
            'Assists per Game': self.messi_stats['Assists'].sum() / self.messi_stats['Matches'].sum(),
            'Peak Season Goals': self.messi_stats['Goals'].max(),
            'Career Span': len(self.messi_stats)
        }
        
        return pd.DataFrame([ronaldo_summary, messi_summary], 
                          index=['Cristiano Ronaldo', 'Lionel Messi'])
    
    def compare_by_age(self):
        """So sánh hiệu suất theo độ tuổi"""
        comparison = pd.DataFrame()
        
        for age in range(17, 39):
            ronaldo_age = self.ronaldo_stats[self.ronaldo_stats['Age'] == age]
            messi_age = self.messi_stats[self.messi_stats['Age'] == age]
            
            if not ronaldo_age.empty and not messi_age.empty:
                comparison.loc[age, 'Ronaldo_Goals'] = ronaldo_age['Goals'].values[0]
                comparison.loc[age, 'Messi_Goals'] = messi_age['Goals'].values[0]
                comparison.loc[age, 'Ronaldo_Assists'] = ronaldo_age['Assists'].values[0]
                comparison.loc[age, 'Messi_Assists'] = messi_age['Assists'].values[0]
        
        return comparison
    
    def trophy_comparison(self):
        """So sánh danh hiệu"""
        ballon_dor = self.trophies[self.trophies['Trophy'] == 'Ballon d\'Or']
        champions_league = self.trophies[self.trophies['Trophy'] == 'Champions League']
        league_titles = self.trophies[self.trophies['Trophy'] == 'League Titles']
        national_trophies = self.trophies[self.trophies['Trophy'] == 'National Trophies']
        
        return {
            'Ballon d\'Or': ballon_dor.set_index('Player')['Count'].to_dict(),
            'Champions League': champions_league.set_index('Player')['Count'].to_dict(),
            'League Titles': league_titles.set_index('Player')['Count'].to_dict(),
            'National Trophies': national_trophies.set_index('Player')['Count'].to_dict()
        }
    
    def peak_performance_analysis(self):
        """Phân tích hiệu suất đỉnh cao"""
        ronaldo_peak = self.ronaldo_stats.loc[self.ronaldo_stats['Goals'].idxmax()]
        messi_peak = self.messi_stats.loc[self.messi_stats['Goals'].idxmax()]
        
        return {
            'Ronaldo Peak Season': {
                'Season': ronaldo_peak['Season'],
                'Age': ronaldo_peak['Age'],
                'Club': ronaldo_peak['Club'],
                'Goals': ronaldo_peak['Goals'],
                'Assists': ronaldo_peak['Assists'],
                'Goals per Game': ronaldo_peak['Goals'] / ronaldo_peak['Matches']
            },
            'Messi Peak Season': {
                'Season': messi_peak['Season'],
                'Age': messi_peak['Age'],
                'Club': messi_peak['Club'],
                'Goals': messi_peak['Goals'],
                'Assists': messi_peak['Assists'],
                'Goals per Game': messi_peak['Goals'] / messi_peak['Matches']
            }
        }
    
    def consistency_analysis(self):
        """Phân tích sự ổn định trong sự nghiệp"""
        ronaldo_consistency = {
            'Goals Std': self.ronaldo_stats['Goals'].std(),
            'Goals Mean': self.ronaldo_stats['Goals'].mean(),
            'Consistency Score': self.ronaldo_stats['Goals'].mean() / self.ronaldo_stats['Goals'].std()
        }
        
        messi_consistency = {
            'Goals Std': self.messi_stats['Goals'].std(),
            'Goals Mean': self.messi_stats['Goals'].mean(),
            'Consistency Score': self.messi_stats['Goals'].mean() / self.messi_stats['Goals'].std()
        }
        
        return pd.DataFrame([ronaldo_consistency, messi_consistency], 
                          index=['Cristiano Ronaldo', 'Lionel Messi'])

if __name__ == "__main__":
    analysis = GOATAnalysis()
    analysis.load_data()
    
    print("=== GOAT ANALYSIS: RONALDO vs MESSI ===")
    print("\n1. CAREER SUMMARY:")
    career_summary = analysis.career_summary()
    print(career_summary)
    
    print("\n2. PEAK PERFORMANCE:")
    peak_analysis = analysis.peak_performance_analysis()
    for player, data in peak_analysis.items():
        print(f"\n{player}:")
        for key, value in data.items():
            print(f"  {key}: {value}")
    
    print("\n3. TROPHY COMPARISON:")
    trophies = analysis.trophy_comparison()
    for trophy, data in trophies.items():
        print(f"\n{trophy}:")
        for player, count in data.items():
            print(f"  {player}: {count}")
    
    print("\n4. CONSISTENCY ANALYSIS:")
    consistency = analysis.consistency_analysis()
    print(consistency)
