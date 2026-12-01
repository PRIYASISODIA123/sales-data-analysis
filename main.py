"""Run the full pipeline: clean -> SQL analysis -> charts."""
from src import clean_data, sql_analysis, visualize

if __name__ == "__main__":
    print("STEP 1: Cleaning data"); clean_data.main()
    print("\nSTEP 2: SQL analysis"); sql_analysis.main()
    print("\nSTEP 3: Visualizations"); visualize.main()
    print("\nDone. Check the outputs/ folder.")
