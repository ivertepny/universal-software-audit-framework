# AWS — Cloud security and architecture (AWS when applicable)

Owner prompt: cloud. References: AWS-WA, PROWLER (thematic).

**Domain evidence gate:** Actual configuration satisfies agreed cloud policy; IaC alone is not proof of deployed state.

### AWS-01
- **Control:** Review IAM role policies, least privilege, resource scoping and cross-account trust from authorized snapshots or IaC.
- **Verify:** Inspect IaC and approved read-only configuration snapshots with account/region context; no cloud mutation.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Actual configuration satisfies agreed cloud policy; IaC alone is not proof of deployed state.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AWS-02
- **Control:** Check root/account guardrails, MFA, separation of environments and audit logging configuration.
- **Verify:** Inspect IaC and approved read-only configuration snapshots with account/region context; no cloud mutation.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Actual configuration satisfies agreed cloud policy; IaC alone is not proof of deployed state.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AWS-03
- **Control:** Review VPC/subnet routing, network boundaries, security groups and intended ingress/egress.
- **Verify:** Inspect IaC and approved read-only configuration snapshots with account/region context; no cloud mutation.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Actual configuration satisfies agreed cloud policy; IaC alone is not proof of deployed state.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AWS-04
- **Control:** Check load balancer/API gateway/WAF configuration, TLS termination and backend exposure.
- **Verify:** Inspect IaC and approved read-only configuration snapshots with account/region context; no cloud mutation.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Actual configuration satisfies agreed cloud policy; IaC alone is not proof of deployed state.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AWS-05
- **Control:** Review S3/object storage block-public-access, bucket policies, encryption, versioning and lifecycle.
- **Verify:** Inspect IaC and approved read-only configuration snapshots with account/region context; no cloud mutation.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Actual configuration satisfies agreed cloud policy; IaC alone is not proof of deployed state.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AWS-06
- **Control:** Assess RDS accessibility, encryption, parameter groups, maintenance, backups and failover.
- **Verify:** Inspect IaC and approved read-only configuration snapshots with account/region context; no cloud mutation.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Actual configuration satisfies agreed cloud policy; IaC alone is not proof of deployed state.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AWS-07
- **Control:** Check EC2/ECS/EKS/Lambda workload identities, patching, metadata access and network boundaries.
- **Verify:** Inspect IaC and approved read-only configuration snapshots with account/region context; no cloud mutation.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Actual configuration satisfies agreed cloud policy; IaC alone is not proof of deployed state.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AWS-08
- **Control:** Review KMS key policies and grants, cross-account access and encryption coverage.
- **Verify:** Inspect IaC and approved read-only configuration snapshots with account/region context; no cloud mutation.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Actual configuration satisfies agreed cloud policy; IaC alone is not proof of deployed state.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AWS-09
- **Control:** Verify Secrets Manager/Parameter Store use and appropriate role-based access.
- **Verify:** Inspect IaC and approved read-only configuration snapshots with account/region context; no cloud mutation.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Actual configuration satisfies agreed cloud policy; IaC alone is not proof of deployed state.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AWS-10
- **Control:** Assess CloudTrail, Config, monitoring, log protection and alert ownership.
- **Verify:** Inspect IaC and approved read-only configuration snapshots with account/region context; no cloud mutation.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Actual configuration satisfies agreed cloud policy; IaC alone is not proof of deployed state.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AWS-11
- **Control:** Review quotas, scaling policies, health checks, service dependencies, regions and AZ coverage.
- **Verify:** Inspect IaC and approved read-only configuration snapshots with account/region context; no cloud mutation.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Actual configuration satisfies agreed cloud policy; IaC alone is not proof of deployed state.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AWS-12
- **Control:** Check cloud configuration drift, tagging, cost allocation and resource ownership.
- **Verify:** Inspect IaC and approved read-only configuration snapshots with account/region context; no cloud mutation.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Actual configuration satisfies agreed cloud policy; IaC alone is not proof of deployed state.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AWS-13
- **Control:** Service Control Policies or equivalent account governance are aligned with allowed operations where used.
- **Verify:** Review authorized policy snapshots and documented account structure.
- **Acceptance:** Service Control Policies or equivalent account governance are aligned with allowed operations where used.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AWS-14
- **Control:** Workload roles cannot assume unrelated roles through excessive trust or permission grants.
- **Verify:** Inspect trust/identity/resource policy relationships.
- **Acceptance:** Workload roles cannot assume unrelated roles through excessive trust or permission grants.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AWS-15
- **Control:** Lambda concurrency, timeout and event retry limits fit downstream capacity.
- **Verify:** Review function config, event source and DB limits.
- **Acceptance:** Lambda concurrency, timeout and event retry limits fit downstream capacity.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AWS-16
- **Control:** S3 lifecycle rules preserve required retention and avoid accidental deletion of mandatory data.
- **Verify:** Review bucket lifecycle against retention policy.
- **Acceptance:** S3 lifecycle rules preserve required retention and avoid accidental deletion of mandatory data.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AWS-17
- **Control:** Queue policies restrict principals and source resources for service-to-service delivery.
- **Verify:** Inspect SQS/SNS policy snapshots and source context.
- **Acceptance:** Queue policies restrict principals and source resources for service-to-service delivery.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AWS-18
- **Control:** ECS/EKS workload networking does not unintentionally bypass egress restrictions.
- **Verify:** Review task/pod network and routing metadata.
- **Acceptance:** ECS/EKS workload networking does not unintentionally bypass egress restrictions.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AWS-19
- **Control:** RDS parameter settings and connection strategy address failover and connection churn.
- **Verify:** Review pool/proxy and failover documentation.
- **Acceptance:** RDS parameter settings and connection strategy address failover and connection churn.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AWS-20
- **Control:** Administrative interfaces are separated from public workload access.
- **Verify:** Inspect ingress patterns and authorized network snapshots.
- **Acceptance:** Administrative interfaces are separated from public workload access.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AWS-21
- **Control:** Cloud monitoring has protected cross-account log delivery and retention.
- **Verify:** Review log destination, write/read roles and lifecycle.
- **Acceptance:** Cloud monitoring has protected cross-account log delivery and retention.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### AWS-22
- **Control:** Cloud secret rotation has tested application reload/reconnection behavior.
- **Verify:** Review documented rotation tests and dependent services.
- **Acceptance:** Cloud secret rotation has tested application reload/reconnection behavior.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).
