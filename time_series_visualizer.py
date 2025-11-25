import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from datetime import datetime

# Import data
df = pd.read_csv('fcc-forum-pageviews.csv', index_col='Date')
df.index = pd.to_datetime(df.index)

# Clean data by removing top and bottom 2.5% of page views
q1 = df['value'].quantile(0.025)
q99 = df['value'].quantile(0.975)
df = df[(df['value'] >= q1) & (df['value'] <= q99)]


def draw_line_plot():
    # Create a copy of the data
    df_line = df.copy()
    
    # Create the figure
    fig, ax = plt.subplots(figsize=(12, 6))
    
    # Plot the line chart
    ax.plot(df_line.index, df_line['value'], color='navy', linewidth=1)
    
    # Set labels and title
    ax.set_title('Daily freeCodeCamp Forum Page Views 5/2016-12/2019')
    ax.set_xlabel('Date')
    ax.set_ylabel('Page Views')
    
    # Adjust layout
    fig.tight_layout()
    
    # Save the figure
    plt.savefig('line_plot.png')
    return fig


def draw_bar_plot():
    # Create a copy of the data
    df_bar = df.copy()
    
    # Add year and month columns
    df_bar['year'] = df_bar.index.year
    df_bar['month'] = df_bar.index.month
    
    # Group by year and month, calculate average
    df_bar_grouped = df_bar.groupby(['year', 'month'])['value'].mean().unstack()
    
    # Create the figure
    fig, ax = plt.subplots(figsize=(12, 6))
    
    # Create bar plot
    df_bar_grouped.plot(kind='bar', ax=ax)
    
    # Set labels and title
    ax.set_xlabel('Years')
    ax.set_ylabel('Average Page Views')
    
    # Set legend
    ax.legend(title='Months', labels=['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
                                       'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'])
    
    # Rotate x-axis labels
    ax.set_xticklabels(ax.get_xticklabels(), rotation=90)
    
    # Adjust layout
    fig.tight_layout()
    
    # Save the figure
    plt.savefig('bar_plot.png')
    return fig


def draw_box_plot():
    # Create a copy of the data
    df_box = df.copy()
    
    # Add year and month columns
    df_box['year'] = df_box.index.year
    df_box['month'] = df_box.index.month
    df_box['month_label'] = df_box.index.strftime('%b')
    
    # Create subplots
    fig, axes = plt.subplots(1, 2, figsize=(15, 6))
    
    # Year-wise box plot
    sns.boxplot(data=df_box, x='year', y='value', ax=axes[0])
    axes[0].set_title('Year-wise Box Plot (Trend)')
    axes[0].set_xlabel('Year')
    axes[0].set_ylabel('Page Views')
    
    # Month-wise box plot
    month_order = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
                   'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    sns.boxplot(data=df_box, x='month_label', y='value', ax=axes[1], order=month_order)
    axes[1].set_title('Month-wise Box Plot (Seasonality)')
    axes[1].set_xlabel('Month')
    axes[1].set_ylabel('Page Views')
    
    # Adjust layout
    fig.tight_layout()
    
    # Save the figure
    plt.savefig('box_plot.png')
    return fig
