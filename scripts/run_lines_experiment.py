import subprocess
from pathlib import Path
import sys

def run_lines_experiment():
    """Run the DLA experiment for lines."""
    try:
        # Change to the lines experiment directory
        lines_dir = Path('experiments/lines')
        
        # Check if directory exists
        if not lines_dir.exists():
            print(f"Error: Directory {lines_dir} does not exist")
            return False
            
        # Check if run_dla_experiment.sh exists
        run_script = lines_dir / 'run_dla_experiment.sh'
        if not run_script.exists():
            print(f"Error: Script {run_script} does not exist")
            return False
            
        # Remove existing runs directory if it exists
        runs_dir = lines_dir / 'runs'
        if runs_dir.exists():
            subprocess.run(['rm', '-r', str(runs_dir)], check=True)
        
        # Run the DLA experiment
        result = subprocess.run([
            str(run_script),
            '-c', 'experiments.csv',
            '-s', 'false'
        ], cwd=str(lines_dir), check=True)
        
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"Error running lines experiment: {e}")
        return False
    except Exception as e:
        print(f"Unexpected error in lines experiment: {e}")
        return False

if __name__ == "__main__":
    success = run_lines_experiment()
    if not success:
        sys.exit(1) 