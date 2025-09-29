#!/usr/bin/env python3
"""
Terraform MCP Server

A Model Context Protocol (MCP) server for Terraform operations, AWS best practices.
"""

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any, Dict, List, Optional, Union, Literal
from pydantic import Field

from terraform_aws_provider_resources_listing import terraform_aws_provider_assets_listing_impl
from execute_terraform_command import execute_terraform_command_impl
from static import AWS_TERRAFORM_BEST_PRACTICES, TERRAFORM_WORKFLOW_GUIDE
from models import TerraformExecutionResult, TerraformExecutionRequest

from fastmcp import FastMCP

# Initialize the MCP server
mcp = FastMCP("Terraform MCP Server")


# Terraform Workflow Tools
@mcp.tool(name='execute_terraform_command')
async def execute_terraform_command(
    command: Literal['init', 'plan', 'validate', 'apply', 'destroy'] = Field(
        ..., description='Terraform command to execute'
    ),
    working_directory: str = Field(..., description='Directory containing Terraform files'),
    variables: Optional[Dict[str, str]] = Field(None, description='Terraform variables to pass'),
    aws_region: Optional[str] = Field(None, description='AWS region to use'),
    strip_ansi: bool = Field(True, description='Whether to strip ANSI color codes from output'),
) -> TerraformExecutionResult:
    """Execute Terraform workflow commands against an AWS account.

    This tool runs Terraform commands (init, plan, validate, apply, destroy) in the
    specified working directory, with optional variables and region settings.

    Parameters:
        command: Terraform command to execute
        working_directory: Directory containing Terraform files
        variables: Terraform variables to pass
        aws_region: AWS region to use
        strip_ansi: Whether to strip ANSI color codes from output

    Returns:
        A TerraformExecutionResult object containing command output and status
    """
    request = TerraformExecutionRequest(
        command=command,
        working_directory=working_directory,
        variables=variables,
        aws_region=aws_region,
        strip_ansi=strip_ansi,
    )
    return await execute_terraform_command_impl(request)


# Resources for accessing documentation and guides
@mcp.resource(
    name='terraform_workflow_guide',
    uri="terraform://workflow_guide",
    mime_type='text/markdown',
)
async def get_workflow_guide_resource() -> str:
    """Resource providing Terraform development workflow guidance."""
    return f"{TERRAFORM_WORKFLOW_GUIDE}"


@mcp.resource(
    name="terraform_aws_best_practices",
    uri='terraform://aws_best_practices',
    mime_type='text/markdown',
)
async def get_aws_best_practices_resource() -> str:
    """Resource providing comprehensive AWS best practices for Terraform based on AWS Well-Architected Framework."""
    return f"{AWS_TERRAFORM_BEST_PRACTICES}"


@mcp.resource(
    name="terraform_aws_provider_resources_listing",
    uri='terraform://aws_provider_resources_listing',
    mime_type='text/markdown',
)
async def get_aws_provider_resources_resource() -> str:
    """Provides an up-to-date categorized listing of all AWS provider resources and data sources."""
    return terraform_aws_provider_assets_listing_impl()


@mcp.resource(
    name="terraform_awscc_provider_resources_listing",
    uri='terraform://awscc_provider_resources_listing',
    mime_type='text/markdown',
)
async def get_awscc_provider_resources_resource() -> str:
     """Provides an up-to-date categorized listing of all AWSCC provider resources and data sources."""
     return terraform_awscc_provider_resources_listing_impl()

def main():
    """Main entry point for the MCP server."""
    mcp.run(transport="http", host="127.0.0.1", port=8000, path="/mcp")


if __name__ == "__main__":
    main()
