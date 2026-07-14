import time
import subprocess
import sys

def run_script(script_name):
    print("=" * 60)
    print(f"Executing: {script_name}...")
    print("=" * 60)
    start_time = time.time()
    
    try:
        # Run script using python interpreter
        result = subprocess.run(
            [sys.executable, script_name],
            check=True,
            text=True,
            capture_output=False # Stream output to parent stdout/stderr directly
        )
        duration = time.time() - start_time
        print(f"\n[SUCCESS] '{script_name}' finished in {duration:.2f} seconds.\n")
        return True
    except subprocess.CalledProcessError as e:
        print(f"\n[ERROR] '{script_name}' failed with exit code {e.returncode}.\n")
        return False

def main():
    pipeline_start = time.time()
    print("RETAIL SALES DATA ANALYSIS PIPELINE - FULL EXECUTION")
    print("=" * 60)
    
    steps = [
        "generate_data.py",
        "data_cleaning.py",
        "sql_queries.py",
        "visualizations.py",
        "excel_dashboard.py"
    ]
    
    for step in steps:
        success = run_script(step)
        if not success:
            print("[CRITICAL] Pipeline halted due to error in step.")
            sys.exit(1)
            
    total_duration = time.time() - pipeline_start
    print("=" * 60)
    print(f"PIPELINE COMPLETED SUCCESSFULLY in {total_duration:.2f} seconds.")
    print("=" * 60)

if __name__ == "__main__":
    main()
