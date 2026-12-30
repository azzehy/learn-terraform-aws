# learn-terraform-aws

Learning Terraform from scratch by building small AWS projects, one folder at a time. The projects follow the AWS Free Tier activities that earn credits.

## Projects

| Folder | What it builds | Terraform topics | Status |
|---|---|---|---|
| `01-budget` | Monthly cost budget with an email alert | Providers, resources, state, variables | Done |
| `02-ec2` | Web server running nginx on EC2 | Data sources, security groups, references, outputs | Done |
| `03-lambda` | Small web app on AWS Lambda | IAM roles, packaging code | In progress |
| `04-database` | RDS or Aurora database | Networking, handling passwords | Planned |
| `05-amplify` | Full-stack web app on Amplify | Modules, remote state | Planned |

Each folder is a separate Terraform project with its own state, so it can be created and destroyed without affecting the others.

## Requirements

- [Terraform](https://developer.hashicorp.com/terraform/install)
- [AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) 2.32 or later, for `aws login`
- An AWS account

## Run a project

1. Sign in to AWS:

   ```
   aws login --profile shop
   ```

   The code uses a profile named `shop` and the `eu-north-1` region. To use your own, change both in the project's `main.tf`.

2. For `01-budget` only, create `01-budget/terraform.tfvars` with the address that should get the alert:

   ```hcl
   alert_email = "you@example.com"
   ```

3. Create the resources, using the folder you want:

   ```
   terraform -chdir=02-ec2 init
   terraform -chdir=02-ec2 plan
   terraform -chdir=02-ec2 apply
   ```

4. Delete them when you finish:

   ```
   terraform -chdir=02-ec2 destroy
   ```

## Cost

Some of these resources cost money or use up credits while they run, especially EC2 and databases. Destroy them when you're done. The budget sends an alert but does not stop spending.

## Files kept out of Git

State files, `.tfvars` files and downloaded providers are ignored, because they can hold private values or are easy to download again.
