import subprocess
import sys

terraform_dir = "/opt/syst/bin/terraform-project"

try:
    # Step 1: Terraform Init
    init = subprocess.run(["terraform", "init"], cwd=terraform_dir, text=True, capture_output=True)

    if init.returncode == 0:
        print("Terraform init completed successfully")
    else:
        print("Terraform initialization failed")
        print(init.stderr)
        init.check_returncode()

    # Step 2: Terraform Plan
    plan = subprocess.run(["terraform", "plan"], cwd=terraform_dir, text=True, capture_output=True)

    if plan.returncode == 0:
        print("Terraform infra plan completed successfully")
        print(plan.stdout)
    else:
        print("Terraform plan failed")
        print(plan.stderr)
        plan.check_returncode()

    # Step 3: Terraform Apply
    apply = subprocess.run(["terraform", "apply", "-auto-approve"], cwd=terraform_dir, text=True, capture_output=True)

    if apply.returncode == 0:
        print("Terraform apply completed successfully")
    else:
        print("Terraform apply failed")
        print(apply.stderr)
        apply.check_returncode()

except subprocess.CalledProcessError as e:
    print(f"Terraform command failed: {e}")
    sys.exit(1)

except FileNotFoundError as e:
    print(f"Terraform executable or directory not found: {e}")
    sys.exit(1)
