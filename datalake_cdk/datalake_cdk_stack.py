from aws_cdk import (
    # Duration,
    Stack,
    # aws_sqs as sqs,
    aws_iam as iam,
    aws_lambda as _lambda,
)
from constructs import Construct

class DatalakeCdkStack(Stack):

    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        # The code that defines your stack goes here

        # example resource
        # queue = sqs.Queue(
        #     self, "DatalakeCdkQueue",
        #     visibility_timeout=Duration.seconds(300),
        # )

        # Create a custom IAM Role for the Lambda function
        lambda_role = iam.Role(
            self, "MyLambdaRole",
            assumed_by=iam.ServicePrincipal("lambda.amazonaws.com"),
            managed_policies=[
                iam.ManagedPolicy.from_aws_managed_policy_name("service-role/AWSLambdaBasicExecutionRole")
            ]
        )

        # Create the Lambda function
        my_lambda = _lambda.Function(
            self, "MySimpleLambda",
            runtime=_lambda.Runtime.PYTHON_3_12,
            handler="index.handler",
            #code=_lambda.Code.from
            code = _lambda.Code.from_inline(
                """
                exports.handler = async function(event) {
                    return {
                        statusCode: 200,
                        body: JSON.stringify('Hellow World!'),
                    };
                };
                """
            ),
            role=lambda_role
        )

