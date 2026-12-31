terraform {
  required_providers {
    aws = {
      source = "hashicorp/aws"
      version = "~> 6.23"
    }

    archive = {
      source = "hashicorp/archive"
      version = "~> 2.7"
    }
  }
}

provider "aws" {
  region = "eu-north-1"
  profile = "shop"
}

