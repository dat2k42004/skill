# Phụ lục kiểm tra 145 nhánh của bản 0.18.0

Ảnh chụp ngày 22/12/2026 phục vụ [báo cáo theo vai trò](review-0.18.0-roles.md). Dùng [registry](../routing/registry.json) và [lock](upstream.lock.json) làm chuẩn khi phát triển. Phụ lục này không tham gia đóng gói.

Cột cuối so khớp từng dòng trong bảng “Bổ sung từ 0.5.0” của [ma trận](source-mapping.md#L59) theo skill, tên nhánh, vai trò, đường dẫn và khoảng dòng nếu có. Dấu *ngoài bảng* chỉ các dòng không có trong phần bổ sung. Các quyết định lịch sử vẫn có thể nằm ở phần đầu ma trận.

Trích dẫn có khoảng dòng là các đoạn ghép theo thứ tự nguồn trong registry. Bản viết lại chỉ liên kết nguồn chính, chưa xác nhận tương đương hành vi. Khối inline trỏ đến điểm vào. Không tính checklist profile hoặc lời nhắc do bộ đóng gói chèn thêm.

## [dev-workflow](../skills/development/dev-workflow/SKILL.md)

| Nhánh | Vai trò | Cách dùng nguồn | Nguồn chính | Bảng bổ sung |
|---|---|---|---|---|
| [route](../skills/development/dev-workflow/SKILL.md) | default | Viết lại | [agent-skills · using-agent-skills](../upstream/agent-skills/skills/using-agent-skills/SKILL.md) | *Ngoài bảng* |
| [parallel](../skills/development/dev-workflow/references/parallel.md) | support | Trích L129-134,49-56,58-64 | [superpowers · dispatching-parallel-agents](../upstream/superpowers/skills/dispatching-parallel-agents/SKILL.md) | *Ngoài bảng* |

## [dev-context](../skills/analysis/dev-context/SKILL.md)

| Nhánh | Vai trò | Cách dùng nguồn | Nguồn chính | Bảng bổ sung |
|---|---|---|---|---|
| [resume](../skills/analysis/dev-context/references/resume.md) | primary | Viết lại | [agent-skills · context-engineering](../upstream/agent-skills/skills/context-engineering/SKILL.md) | Khớp |
| [memory](../skills/analysis/dev-context/references/memory.md) | primary | Viết lại | [agent-skills · context-engineering](../upstream/agent-skills/skills/context-engineering/SKILL.md) | Khớp |
| [checkpoint](../skills/analysis/dev-context/references/checkpoint.md) | primary | Viết lại | [mattpocock-skills · handoff](../upstream/mattpocock-skills/skills/productivity/handoff/SKILL.md) | Khớp |
| [lessons](../skills/analysis/dev-context/references/lessons.md) | support | Viết lại | [agent-skills · debugging-and-error-recovery](../upstream/agent-skills/skills/debugging-and-error-recovery/SKILL.md) | Khớp |
| [record](../skills/analysis/dev-context/references/record.md) | support | Viết lại | [agent-skills · context-engineering](../upstream/agent-skills/skills/context-engineering/SKILL.md) | Khớp |
| [map](../skills/analysis/dev-context/references/map.md) | default | Trích L82,90,94-98,105 | [agent-skills · context-engineering](../upstream/agent-skills/skills/context-engineering/SKILL.md) | *Ngoài bảng* |

## [dev-design-analysis](../skills/analysis/dev-design-analysis/SKILL.md)

| Nhánh | Vai trò | Cách dùng nguồn | Nguồn chính | Bảng bổ sung |
|---|---|---|---|---|
| [scope](../skills/analysis/dev-design-analysis/references/scope.md) | primary | Viết lại | [agent-skills · spec-driven-development](../upstream/agent-skills/skills/spec-driven-development/SKILL.md) | *Ngoài bảng* |
| [clarify](../skills/analysis/dev-design-analysis/references/clarify.md) | primary | Viết lại | [superpowers · brainstorming](../upstream/superpowers/skills/brainstorming/SKILL.md) | *Ngoài bảng* |
| [trace](../skills/analysis/dev-design-analysis/references/trace.md) | default | Nội bộ | — | *Ngoài bảng* |
| [challenge](../skills/analysis/dev-design-analysis/references/challenge.md) | support | Viết lại | [agent-skills · doubt-driven-development](../upstream/agent-skills/skills/doubt-driven-development/SKILL.md) | Khớp |

## [dev-planning](../skills/development/dev-planning/SKILL.md)

| Nhánh | Vai trò | Cách dùng nguồn | Nguồn chính | Bảng bổ sung |
|---|---|---|---|---|
| [interfaces](../skills/development/dev-planning/references/interfaces.md) | primary | Trích L25-32,34-41,165-175 | [superpowers · writing-plans](../upstream/superpowers/skills/writing-plans/SKILL.md) | *Ngoài bảng* |
| [slices](../skills/development/dev-planning/references/slices.md) | default | Trích L24-31,35-55,57-75,215-221,248-250 | [agent-skills · planning-and-task-breakdown](../upstream/agent-skills/skills/planning-and-task-breakdown/SKILL.md) | *Ngoài bảng* |

## [dev-implementation](../skills/development/dev-implementation/SKILL.md)

| Nhánh | Vai trò | Cách dùng nguồn | Nguồn chính | Bảng bổ sung |
|---|---|---|---|---|
| [refactor](../skills/development/dev-implementation/references/refactor.md) | primary | Trích L32-42,113-117,169,175-183 | [agent-skills · code-simplification](../upstream/agent-skills/skills/code-simplification/SKILL.md) | Khớp |
| [execute](../skills/development/dev-implementation/references/execute.md) | primary | Viết lại | [superpowers · executing-plans](../upstream/superpowers/skills/executing-plans/SKILL.md) | Khớp |
| [increment](../skills/development/dev-implementation/references/increment.md) | default | Trích L115-124,143-145,211 | [agent-skills · incremental-implementation](../upstream/agent-skills/skills/incremental-implementation/SKILL.md) | Khớp |
| [api](../skills/development/dev-implementation/references/api.md) | support | Trích L65-74,93-95 | [agent-skills · source-driven-development](../upstream/agent-skills/skills/source-driven-development/SKILL.md) | Khớp |
| [mapping](../skills/development/dev-implementation/references/mapping.md) | support | Viết lại | [agent-skills · spec-driven-development](../upstream/agent-skills/skills/spec-driven-development/SKILL.md) | Khớp |
| [service](../skills/development/dev-implementation/references/service.md) | support | Viết lại | [wshobson-agents · architecture-patterns](../upstream/wshobson-agents/plugins/backend-development/skills/architecture-patterns/SKILL.md) | Khớp |
| [contract](../skills/development/dev-implementation/references/contract.md) | support | Viết lại | [wshobson-agents · api-design-principles](../upstream/wshobson-agents/plugins/backend-development/skills/api-design-principles/SKILL.md) | Khớp |
| [queries](../skills/development/dev-implementation/references/queries.md) | support | Viết lại | [wshobson-agents · sql-optimization-patterns](../upstream/wshobson-agents/plugins/developer-essentials/skills/sql-optimization-patterns/SKILL.md) | Khớp |
| [migration](../skills/development/dev-implementation/references/migration.md) | support | Viết lại | [wshobson-agents · database-migration](../upstream/wshobson-agents/plugins/framework-migration/skills/database-migration/SKILL.md) | Khớp |
| [transaction](../skills/development/dev-implementation/references/transaction.md) | support | Viết lại | [github-awesome-copilot · java-hibernate-jpa/locking-transactions-caching.md](../upstream/github-awesome-copilot/skills/java-hibernate-jpa/references/locking-transactions-caching.md) | Khớp |
| [replay](../skills/development/dev-implementation/references/replay.md) | support | Viết lại | [agent-skills · api-and-interface-design](../upstream/agent-skills/skills/api-and-interface-design/SKILL.md) | Khớp |
| [failure](../skills/development/dev-implementation/references/failure.md) | support | Viết lại | [wshobson-agents · python-error-handling](../upstream/wshobson-agents/plugins/python-development/skills/python-error-handling/SKILL.md) | Khớp |
| [python](../skills/development/dev-implementation/references/python.md) | support | Viết lại | [wshobson-agents · python-design-patterns](../upstream/wshobson-agents/plugins/python-development/skills/python-design-patterns/SKILL.md) | Khớp |
| [minimal](../skills/development/dev-implementation/references/minimal.md) | support | Viết lại | [github-awesome-copilot · aspnet-minimal-api-openapi](../upstream/github-awesome-copilot/skills/aspnet-minimal-api-openapi/SKILL.md) | Khớp |
| [ef](../skills/development/dev-implementation/references/ef.md) | support | Viết lại | [github-awesome-copilot · ef-core](../upstream/github-awesome-copilot/skills/ef-core/SKILL.md) | Khớp |
| [spring](../skills/development/dev-implementation/references/spring.md) | support | Viết lại | [github-awesome-copilot · java-springboot](../upstream/github-awesome-copilot/skills/java-springboot/SKILL.md) | Khớp |
| [jpa](../skills/development/dev-implementation/references/jpa.md) | support | Viết lại | [github-awesome-copilot · java-hibernate-jpa](../upstream/github-awesome-copilot/skills/java-hibernate-jpa/SKILL.md) | Khớp |

## [dev-testing](../skills/development/dev-testing/SKILL.md)

| Nhánh | Vai trò | Cách dùng nguồn | Nguồn chính | Bảng bổ sung |
|---|---|---|---|---|
| [run](../skills/development/dev-testing/SKILL.md) | primary | Viết lại | [superpowers · verification-before-completion](../upstream/superpowers/skills/verification-before-completion/SKILL.md) | Khớp |
| [audit](../skills/development/dev-testing/references/audit.md) | primary | Viết lại | [github-awesome-copilot · test-gap-audit](../upstream/github-awesome-copilot/skills/test-gap-audit/SKILL.md) | Khớp |
| [strategy](../skills/development/dev-testing/references/strategy.md) | primary | Trích L175-186,234-248,303-312 | [agent-skills · test-driven-development](../upstream/agent-skills/skills/test-driven-development/SKILL.md) | Khớp |
| [cycle](../skills/development/dev-testing/references/cycle.md) | default | Trích L71-73,113,121-124,130-132,168,176-181,195-202 | [superpowers · test-driven-development](../upstream/superpowers/skills/test-driven-development/SKILL.md) | Khớp |
| [runner](../skills/development/dev-testing/references/runner.md) | support | Trích L28-32 | [agent-skills · test-driven-development](../upstream/agent-skills/skills/test-driven-development/SKILL.md) | Khớp |
| [quality](../skills/development/dev-testing/references/quality.md) | support | Trích L157-169,171-184 | [superpowers · skills/writing-good-tests.md](../upstream/superpowers/skills/test-driven-development/writing-good-tests.md) | Khớp |
| [patterns](../skills/development/dev-testing/references/patterns.md) | support | Trích L16-31 | [agent-skills · references/testing-patterns.md](../upstream/agent-skills/skills/test-driven-development/references/shared/testing-patterns.md) | Khớp |
| [requirements](../skills/development/dev-testing/references/requirements.md) | support | Viết lại | [agent-skills · spec-driven-development](../upstream/agent-skills/skills/spec-driven-development/SKILL.md) | Khớp |
| [partitions](../skills/development/dev-testing/references/partitions.md) | support | Viết lại | [github-awesome-copilot · breakdown-test](../upstream/github-awesome-copilot/skills/breakdown-test/SKILL.md) | Khớp |
| [decisions](../skills/development/dev-testing/references/decisions.md) | support | Viết lại | [github-awesome-copilot · breakdown-test](../upstream/github-awesome-copilot/skills/breakdown-test/SKILL.md) | Khớp |
| [states](../skills/development/dev-testing/references/states.md) | support | Viết lại | [github-awesome-copilot · breakdown-test](../upstream/github-awesome-copilot/skills/breakdown-test/SKILL.md) | Khớp |
| [unit](../skills/development/dev-testing/references/unit.md) | support | Viết lại | [mattpocock-skills · tdd](../upstream/mattpocock-skills/skills/engineering/tdd/SKILL.md) | Khớp |
| [integration](../skills/development/dev-testing/references/integration.md) | support | Viết lại | [agent-skills · test-driven-development](../upstream/agent-skills/skills/test-driven-development/SKILL.md) | Khớp |
| [contract](../skills/development/dev-testing/references/contract.md) | support | Viết lại | [agent-skills · api-and-interface-design](../upstream/agent-skills/skills/api-and-interface-design/SKILL.md) | Khớp |
| [transaction](../skills/development/dev-testing/references/transaction.md) | support | Viết lại | [github-awesome-copilot · java-hibernate-jpa/locking-transactions-caching.md](../upstream/github-awesome-copilot/skills/java-hibernate-jpa/references/locking-transactions-caching.md) | Khớp |
| [data](../skills/development/dev-testing/references/data.md) | support | Viết lại | [wshobson-agents · data-quality-frameworks](../upstream/wshobson-agents/plugins/data-engineering/skills/data-quality-frameworks/SKILL.md) | Khớp |
| [regression](../skills/development/dev-testing/references/regression.md) | support | Viết lại | [superpowers · test-driven-development](../upstream/superpowers/skills/test-driven-development/SKILL.md) | Khớp |
| [python](../skills/development/dev-testing/references/python.md) | support | Viết lại | [wshobson-agents · python-testing-patterns](../upstream/wshobson-agents/plugins/python-development/skills/python-testing-patterns/SKILL.md) | Khớp |
| [spring](../skills/development/dev-testing/references/spring.md) | support | Viết lại | [github-awesome-copilot · spring-boot-testing](../upstream/github-awesome-copilot/skills/spring-boot-testing/SKILL.md) | Khớp |
| [containers](../skills/development/dev-testing/references/containers.md) | support | Viết lại | [github-awesome-copilot · java-testcontainers](../upstream/github-awesome-copilot/skills/java-testcontainers/SKILL.md) | Khớp |

## [dev-debugging](../skills/development/dev-debugging/SKILL.md)

| Nhánh | Vai trò | Cách dùng nguồn | Nguồn chính | Bảng bổ sung |
|---|---|---|---|---|
| [intermittent](../skills/development/dev-debugging/references/intermittent.md) | primary | Viết lại | [agent-skills · debugging-and-error-recovery](../upstream/agent-skills/skills/debugging-and-error-recovery/SKILL.md) | Khớp |
| [localize](../skills/development/dev-debugging/references/localize.md) | primary | Trích L91-101,190-196,198-199 | [agent-skills · debugging-and-error-recovery](../upstream/agent-skills/skills/debugging-and-error-recovery/SKILL.md) | Khớp |
| [investigate](../skills/development/dev-debugging/references/investigate.md) | default | Trích L48-68,120-141,143-160,168-170,180-183,186-188 | [superpowers · systematic-debugging](../upstream/superpowers/skills/systematic-debugging/SKILL.md) | Khớp |
| [tracing](../skills/development/dev-debugging/references/tracing.md) | support | Viết lại | [superpowers · skills/root-cause-tracing.md](../upstream/superpowers/skills/systematic-debugging/root-cause-tracing.md) | Khớp |
| [waiting](../skills/development/dev-debugging/references/waiting.md) | support | Trích L34-46,89-93 | [superpowers · skills/condition-based-waiting.md](../upstream/superpowers/skills/systematic-debugging/condition-based-waiting.md) | Khớp |
| [defense](../skills/development/dev-debugging/references/defense.md) | support | Trích L14-18 | [superpowers · skills/defense-in-depth.md](../upstream/superpowers/skills/systematic-debugging/defense-in-depth.md) | Khớp |
| [feedback](../skills/development/dev-debugging/references/feedback.md) | support | Viết lại | [mattpocock-skills · diagnosing-bugs](../upstream/mattpocock-skills/skills/engineering/diagnosing-bugs/SKILL.md) | Khớp |
| [debug-api](../skills/development/dev-debugging/references/debug-api.md) | support | Viết lại | [agent-skills · api-and-interface-design](../upstream/agent-skills/skills/api-and-interface-design/SKILL.md) | Khớp |
| [debug-database](../skills/development/dev-debugging/references/debug-database.md) | support | Viết lại | [wshobson-agents · sql-optimization-patterns](../upstream/wshobson-agents/plugins/developer-essentials/skills/sql-optimization-patterns/SKILL.md) | Khớp |
| [debug-concurrency](../skills/development/dev-debugging/references/debug-concurrency.md) | support | Viết lại | [github-awesome-copilot · java-hibernate-jpa/locking-transactions-caching.md](../upstream/github-awesome-copilot/skills/java-hibernate-jpa/references/locking-transactions-caching.md) | Khớp |
| [debug-performance](../skills/development/dev-debugging/references/debug-performance.md) | support | Viết lại | [wshobson-agents · sql-optimization-patterns](../upstream/wshobson-agents/plugins/developer-essentials/skills/sql-optimization-patterns/SKILL.md) | Khớp |
| [debug-integration](../skills/development/dev-debugging/references/debug-integration.md) | support | Viết lại | [superpowers · systematic-debugging](../upstream/superpowers/skills/systematic-debugging/SKILL.md) | Khớp |
| [debug-regression](../skills/development/dev-debugging/references/debug-regression.md) | support | Viết lại | [mattpocock-skills · diagnosing-bugs](../upstream/mattpocock-skills/skills/engineering/diagnosing-bugs/SKILL.md) | Khớp |
| [java-debugging](../skills/development/dev-debugging/references/java-debugging.md) | support | Viết lại | [github-awesome-copilot · java-debugging](../upstream/github-awesome-copilot/skills/java-debugging/SKILL.md) | Khớp |
| [java-diagnostics](../skills/development/dev-debugging/references/java-diagnostics.md) | support | Viết lại | [github-awesome-copilot · java-diagnostics](../upstream/github-awesome-copilot/skills/java-diagnostics/SKILL.md) | Khớp |
| [java-hibernate-jpa](../skills/development/dev-debugging/references/java-hibernate-jpa.md) | support | Viết lại | [github-awesome-copilot · java-hibernate-jpa](../upstream/github-awesome-copilot/skills/java-hibernate-jpa/SKILL.md) | Khớp |

## [dev-review](../skills/development/dev-review/SKILL.md)

| Nhánh | Vai trò | Cách dùng nguồn | Nguồn chính | Bảng bổ sung |
|---|---|---|---|---|
| [feedback](../skills/development/dev-review/references/feedback.md) | primary | Trích L68-84,113-129 | [superpowers · receiving-code-review](../upstream/superpowers/skills/receiving-code-review/SKILL.md) | Khớp |
| [acceptance](../skills/development/dev-review/references/acceptance.md) | primary | Trích L27-33,38-48 | [superpowers · verification-before-completion](../upstream/superpowers/skills/verification-before-completion/SKILL.md) | Khớp |
| [diff](../skills/development/dev-review/references/diff.md) | default | Viết lại | [mattpocock-skills · code-review](../upstream/mattpocock-skills/skills/engineering/code-review/SKILL.md) | Khớp |
| [business](../skills/development/dev-review/references/business.md) | support | Viết lại | [mattpocock-skills · code-review](../upstream/mattpocock-skills/skills/engineering/code-review/SKILL.md) | Khớp |
| [architecture](../skills/development/dev-review/references/architecture.md) | support | Viết lại | [agent-skills · code-review-and-quality](../upstream/agent-skills/skills/code-review-and-quality/SKILL.md) | Khớp |
| [code](../skills/development/dev-review/references/code.md) | support | Viết lại | [agent-skills · code-review-and-quality](../upstream/agent-skills/skills/code-review-and-quality/SKILL.md) | Khớp |
| [database](../skills/development/dev-review/references/database.md) | support | Viết lại | [github-awesome-copilot · sql-code-review](../upstream/github-awesome-copilot/skills/sql-code-review/SKILL.md) | Khớp |
| [tests](../skills/development/dev-review/references/tests.md) | support | Viết lại | [github-awesome-copilot · test-gap-audit](../upstream/github-awesome-copilot/skills/test-gap-audit/SKILL.md) | Khớp |
| [security](../skills/development/dev-review/references/security.md) | support | Viết lại | [agent-skills · security-and-hardening](../upstream/agent-skills/skills/security-and-hardening/SKILL.md) | Khớp |
| [performance](../skills/development/dev-review/references/performance.md) | support | Viết lại | [agent-skills · performance-optimization](../upstream/agent-skills/skills/performance-optimization/SKILL.md) | Khớp |
| [independent](../skills/development/dev-review/references/independent.md) | support | Viết lại | [superpowers · requesting-code-review](../upstream/superpowers/skills/requesting-code-review/SKILL.md) | Khớp |

## [dev-qa-triage](../skills/analysis/dev-qa-triage/SKILL.md)

| Nhánh | Vai trò | Cách dùng nguồn | Nguồn chính | Bảng bổ sung |
|---|---|---|---|---|
| [verdict](../skills/analysis/dev-qa-triage/references/verdict.md) | default | Viết lại | [mattpocock-skills · triage](../upstream/mattpocock-skills/skills/engineering/triage/SKILL.md) | Khớp |
| [report](../skills/analysis/dev-qa-triage/references/report.md) | support | Viết lại | [github-awesome-copilot · bug-reproduction-brief](../upstream/github-awesome-copilot/skills/bug-reproduction-brief/SKILL.md) | Khớp |
| [reproduce](../skills/analysis/dev-qa-triage/references/reproduce.md) | support | Viết lại | [mattpocock-skills · diagnosing-bugs](../upstream/mattpocock-skills/skills/engineering/diagnosing-bugs/SKILL.md) | Khớp |
| [impact](../skills/analysis/dev-qa-triage/references/impact.md) | support | Viết lại | [wshobson-agents · incident-runbook-templates](../upstream/wshobson-agents/plugins/incident-response/skills/incident-runbook-templates/SKILL.md) | Khớp |
| [pushback](../skills/analysis/dev-qa-triage/references/pushback.md) | support | Viết lại | [superpowers · receiving-code-review](../upstream/superpowers/skills/receiving-code-review/SKILL.md) | Khớp |

## [dev-clarify](../skills/analysis/dev-clarify/SKILL.md)

| Nhánh | Vai trò | Cách dùng nguồn | Nguồn chính | Bảng bổ sung |
|---|---|---|---|---|
| [goal](../skills/analysis/dev-clarify/references/goal.md) | primary | Viết lại | [agent-skills · interview-me](../upstream/agent-skills/skills/interview-me/SKILL.md) | Khớp |
| [round](../skills/analysis/dev-clarify/references/round.md) | default | Viết lại | [mattpocock-skills · grilling](../upstream/mattpocock-skills/skills/productivity/grilling/SKILL.md) | Khớp |

## [dev-solution](../skills/architecture/dev-solution/SKILL.md)

| Nhánh | Vai trò | Cách dùng nguồn | Nguồn chính | Bảng bổ sung |
|---|---|---|---|---|
| [impact](../skills/architecture/dev-solution/references/impact.md) | primary | Viết lại | [github-awesome-copilot · sql-object-impact-analysis](../upstream/github-awesome-copilot/skills/sql-object-impact-analysis/SKILL.md) | Khớp |
| [improve](../skills/architecture/dev-solution/references/improve.md) | primary | Viết lại | [mattpocock-skills · improve-codebase-architecture](../upstream/mattpocock-skills/skills/engineering/improve-codebase-architecture/SKILL.md) | Khớp |
| [migration](../skills/architecture/dev-solution/references/migration.md) | primary | Viết lại | [agent-skills · deprecation-and-migration](../upstream/agent-skills/skills/deprecation-and-migration/SKILL.md) | Khớp |
| [transaction](../skills/architecture/dev-solution/references/transaction.md) | primary | Viết lại | [github-awesome-copilot · java-hibernate-jpa/locking-transactions-caching.md](../upstream/github-awesome-copilot/skills/java-hibernate-jpa/references/locking-transactions-caching.md) | Khớp |
| [database](../skills/architecture/dev-solution/references/database.md) | primary | Viết lại | [github-awesome-copilot · sql-code-review](../upstream/github-awesome-copilot/skills/sql-code-review/SKILL.md) | Khớp |
| [api](../skills/architecture/dev-solution/references/api.md) | primary | Viết lại | [agent-skills · api-and-interface-design](../upstream/agent-skills/skills/api-and-interface-design/SKILL.md) | Khớp |
| [module](../skills/architecture/dev-solution/references/module.md) | primary | Viết lại | [mattpocock-skills · codebase-design](../upstream/mattpocock-skills/skills/engineering/codebase-design/SKILL.md) | Khớp |
| [quality](../skills/architecture/dev-solution/references/quality.md) | primary | Viết lại | [wshobson-agents · slo-implementation](../upstream/wshobson-agents/plugins/observability-monitoring/skills/slo-implementation/SKILL.md) | Khớp |
| [boundary](../skills/architecture/dev-solution/references/boundary.md) | default | Viết lại | [wshobson-agents · architecture-patterns](../upstream/wshobson-agents/plugins/backend-development/skills/architecture-patterns/SKILL.md) | Khớp |
| [map](../skills/architecture/dev-solution/references/map.md) | support | Viết lại | [github-awesome-copilot · architecture-blueprint-generator](../upstream/github-awesome-copilot/skills/architecture-blueprint-generator/SKILL.md) | Khớp |
| [web](../skills/architecture/dev-solution/references/web.md) | support | Viết lại | [wshobson-agents · api-design-principles](../upstream/wshobson-agents/plugins/backend-development/skills/api-design-principles/SKILL.md) | Khớp |

## [dev-code-standards](../skills/architecture/dev-code-standards/SKILL.md)

| Nhánh | Vai trò | Cách dùng nguồn | Nguồn chính | Bảng bổ sung |
|---|---|---|---|---|
| [audit](../skills/architecture/dev-code-standards/references/audit.md) | primary | Viết lại | [agent-skills · code-review-and-quality](../upstream/agent-skills/skills/code-review-and-quality/SKILL.md) | Khớp |
| [refresh](../skills/architecture/dev-code-standards/references/refresh.md) | primary | Viết lại | [github-awesome-copilot · generate-custom-instructions-from-codebase](../upstream/github-awesome-copilot/skills/generate-custom-instructions-from-codebase/SKILL.md) | Khớp |
| [layout](../skills/architecture/dev-code-standards/references/layout.md) | primary | Viết lại | [github-awesome-copilot · folder-structure-blueprint-generator](../upstream/github-awesome-copilot/skills/folder-structure-blueprint-generator/SKILL.md) | Khớp |
| [standard](../skills/architecture/dev-code-standards/references/standard.md) | default | Viết lại | [github-awesome-copilot · copilot-instructions-blueprint-generator](../upstream/github-awesome-copilot/skills/copilot-instructions-blueprint-generator/SKILL.md) | Khớp |
| [record](../skills/architecture/dev-code-standards/references/record.md) | support | Viết lại | [agent-skills · constraint-driven-development](../upstream/agent-skills/skills/constraint-driven-development/SKILL.md) | Khớp |

## [dev-security](../skills/security/dev-security/SKILL.md)

| Nhánh | Vai trò | Cách dùng nguồn | Nguồn chính | Bảng bổ sung |
|---|---|---|---|---|
| [baseline](../skills/security/dev-security/references/baseline.md) | default | Viết lại | [agent-skills · security-and-hardening](../upstream/agent-skills/skills/security-and-hardening/SKILL.md) | Khớp |
| [model](../skills/security/dev-security/references/model.md) | support | Viết lại | [github-awesome-copilot · threat-model-analyst](../upstream/github-awesome-copilot/skills/threat-model-analyst/SKILL.md) | Khớp |
| [identity](../skills/security/dev-security/references/identity.md) | support | Viết lại | [wshobson-agents · auth-implementation-patterns](../upstream/wshobson-agents/plugins/developer-essentials/skills/auth-implementation-patterns/SKILL.md) | Khớp |
| [ownership](../skills/security/dev-security/references/ownership.md) | support | Viết lại | [agent-skills · security-and-hardening](../upstream/agent-skills/skills/security-and-hardening/SKILL.md) | Khớp |
| [validation](../skills/security/dev-security/references/validation.md) | support | Viết lại | [agent-skills · api-and-interface-design](../upstream/agent-skills/skills/api-and-interface-design/SKILL.md) | Khớp |
| [sql](../skills/security/dev-security/references/sql.md) | support | Viết lại | [github-awesome-copilot · sql-code-review](../upstream/github-awesome-copilot/skills/sql-code-review/SKILL.md) | Khớp |
| [api](../skills/security/dev-security/references/api.md) | support | Viết lại | [agent-skills · security-and-hardening](../upstream/agent-skills/skills/security-and-hardening/SKILL.md) | Khớp |
| [session](../skills/security/dev-security/references/session.md) | support | Viết lại | [wshobson-agents · auth-implementation-patterns](../upstream/wshobson-agents/plugins/developer-essentials/skills/auth-implementation-patterns/SKILL.md) | Khớp |
| [secrets](../skills/security/dev-security/references/secrets.md) | support | Viết lại | [wshobson-agents · secrets-management](../upstream/wshobson-agents/plugins/cicd-automation/skills/secrets-management/SKILL.md) | Khớp |
| [data](../skills/security/dev-security/references/data.md) | support | Viết lại | [agent-skills · security-and-hardening](../upstream/agent-skills/skills/security-and-hardening/SKILL.md) | Khớp |
| [db-permissions](../skills/security/dev-security/references/db-permissions.md) | support | Viết lại | [github-awesome-copilot · sql-code-review](../upstream/github-awesome-copilot/skills/sql-code-review/SKILL.md) | Khớp |
| [testing](../skills/security/dev-security/references/testing.md) | support | Viết lại | [wshobson-agents · security-requirement-extraction](../upstream/wshobson-agents/plugins/security-scanning/skills/security-requirement-extraction/SKILL.md) | Khớp |
| [dependencies](../skills/security/dev-security/references/dependencies.md) | support | Viết lại | [wshobson-agents · dependency-upgrade](../upstream/wshobson-agents/plugins/framework-migration/skills/dependency-upgrade/SKILL.md) | Khớp |

## [dev-ui-ux](../skills/ui-ux/dev-ui-ux/SKILL.md)

| Nhánh | Vai trò | Cách dùng nguồn | Nguồn chính | Bảng bổ sung |
|---|---|---|---|---|
| [visual](../skills/ui-ux/dev-ui-ux/references/visual.md) | primary | Viết lại | [github-awesome-copilot · web-design-reviewer](../upstream/github-awesome-copilot/skills/web-design-reviewer/SKILL.md) | Khớp |
| [system](../skills/ui-ux/dev-ui-ux/references/system.md) | primary | Viết lại | [wshobson-agents · design-system-patterns](../upstream/wshobson-agents/plugins/ui-design/skills/design-system-patterns/SKILL.md) | Khớp |
| [screen](../skills/ui-ux/dev-ui-ux/references/screen.md) | default | Viết lại | [agent-skills · frontend-ui-engineering](../upstream/agent-skills/skills/frontend-ui-engineering/SKILL.md) | Khớp |
| [access](../skills/ui-ux/dev-ui-ux/references/access.md) | support | Viết lại | [agent-skills · accessibility-engineering](../upstream/agent-skills/skills/accessibility-engineering/SKILL.md) | Khớp |
| [browser](../skills/ui-ux/dev-ui-ux/references/browser.md) | support | Viết lại | [agent-skills · browser-testing-with-devtools](../upstream/agent-skills/skills/browser-testing-with-devtools/SKILL.md) | Khớp |
| [style](../skills/ui-ux/dev-ui-ux/references/style.md) | support | Viết lại | [nextlevelbuilder-ui-ux-pro-max-skill · ui-ux-pro-max](../upstream/nextlevelbuilder-ui-ux-pro-max-skill/.claude/skills/ui-ux-pro-max/SKILL.md) | Khớp |

## [dev-release](../skills/operations/dev-release/SKILL.md)

| Nhánh | Vai trò | Cách dùng nguồn | Nguồn chính | Bảng bổ sung |
|---|---|---|---|---|
| [pipeline](../skills/operations/dev-release/references/pipeline.md) | primary | Viết lại | [wshobson-agents · deployment-pipeline-design](../upstream/wshobson-agents/plugins/cicd-automation/skills/deployment-pipeline-design/SKILL.md) | Khớp |
| [rollout](../skills/operations/dev-release/references/rollout.md) | default | Viết lại | [agent-skills · shipping-and-launch](../upstream/agent-skills/skills/shipping-and-launch/SKILL.md) | Khớp |
| [deploy](../skills/operations/dev-release/references/deploy.md) | support | Viết lại | [agent-skills · ci-cd-and-automation](../upstream/agent-skills/skills/ci-cd-and-automation/SKILL.md) | Khớp |

## [dev-operations](../skills/operations/dev-operations/SKILL.md)

| Nhánh | Vai trò | Cách dùng nguồn | Nguồn chính | Bảng bổ sung |
|---|---|---|---|---|
| [incident](../skills/operations/dev-operations/references/incident.md) | primary | Viết lại | [wshobson-agents · incident-runbook-templates](../upstream/wshobson-agents/plugins/incident-response/skills/incident-runbook-templates/SKILL.md) | Khớp |
| [postmortem](../skills/operations/dev-operations/references/postmortem.md) | primary | Viết lại | [wshobson-agents · postmortem-writing](../upstream/wshobson-agents/plugins/incident-response/skills/postmortem-writing/SKILL.md) | Khớp |
| [resources](../skills/operations/dev-operations/references/resources.md) | primary | Viết lại | [agent-skills · performance-optimization](../upstream/agent-skills/skills/performance-optimization/SKILL.md) | Khớp |
| [monitor](../skills/operations/dev-operations/references/monitor.md) | default | Viết lại | [agent-skills · observability-and-instrumentation](../upstream/agent-skills/skills/observability-and-instrumentation/SKILL.md) | Khớp |
| [slo](../skills/operations/dev-operations/references/slo.md) | support | Viết lại | [wshobson-agents · slo-implementation](../upstream/wshobson-agents/plugins/observability-monitoring/skills/slo-implementation/SKILL.md) | Khớp |
| [cost](../skills/operations/dev-operations/references/cost.md) | support | Viết lại | [wshobson-agents · cost-optimization](../upstream/wshobson-agents/plugins/cloud-infrastructure/skills/cost-optimization/SKILL.md) | Khớp |

## [dev-handover](../skills/documentation/dev-handover/SKILL.md)

| Nhánh | Vai trò | Cách dùng nguồn | Nguồn chính | Bảng bổ sung |
|---|---|---|---|---|
| [session](../skills/documentation/dev-handover/references/session.md) | primary | Viết lại | [mattpocock-skills · handoff](../upstream/mattpocock-skills/skills/productivity/handoff/SKILL.md) | Khớp |
| [delivery](../skills/documentation/dev-handover/references/delivery.md) | default | Viết lại | [agent-skills · documentation-and-adrs](../upstream/agent-skills/skills/documentation-and-adrs/SKILL.md) | Khớp |

## [dev-database](../skills/database/dev-database/SKILL.md)

| Nhánh | Vai trò | Cách dùng nguồn | Nguồn chính | Bảng bổ sung |
|---|---|---|---|---|
| [migration](../skills/database/dev-database/references/migration.md) | primary | Viết lại | [wshobson-agents · database-migration](../upstream/wshobson-agents/plugins/framework-migration/skills/database-migration/SKILL.md) | Khớp |
| [reconcile](../skills/database/dev-database/references/reconcile.md) | primary | Viết lại | [github-awesome-copilot · sql-server-table-reconciliation](../upstream/github-awesome-copilot/skills/sql-server-table-reconciliation/SKILL.md) | Khớp |
| [quality](../skills/database/dev-database/references/quality.md) | primary | Viết lại | [wshobson-agents · data-quality-frameworks](../upstream/wshobson-agents/plugins/data-engineering/skills/data-quality-frameworks/SKILL.md) | Khớp |
| [transform](../skills/database/dev-database/references/transform.md) | primary | Viết lại | [wshobson-agents · dbt-transformation-patterns](../upstream/wshobson-agents/plugins/data-engineering/skills/dbt-transformation-patterns/SKILL.md) | Khớp |
| [model](../skills/database/dev-database/references/model.md) | primary | Viết lại | [wshobson-agents · dbt-transformation-patterns/details.md](../upstream/wshobson-agents/plugins/data-engineering/skills/dbt-transformation-patterns/references/details.md) | Khớp |
| [design](../skills/database/dev-database/references/design.md) | primary | Viết lại | [wshobson-agents · postgresql-table-design](../upstream/wshobson-agents/plugins/database-design/skills/postgresql-table-design/SKILL.md) | Khớp |
| [transaction](../skills/database/dev-database/references/transaction.md) | primary | Viết lại | [github-awesome-copilot · java-hibernate-jpa/locking-transactions-caching.md](../upstream/github-awesome-copilot/skills/java-hibernate-jpa/references/locking-transactions-caching.md) | Khớp |
| [orm](../skills/database/dev-database/references/orm.md) | primary | Viết lại | [github-awesome-copilot · java-hibernate-jpa/queries-pagination-batching.md](../upstream/github-awesome-copilot/skills/java-hibernate-jpa/references/queries-pagination-batching.md) | Khớp |
| [optimize](../skills/database/dev-database/references/optimize.md) | primary | Viết lại | [wshobson-agents · sql-optimization-patterns](../upstream/wshobson-agents/plugins/developer-essentials/skills/sql-optimization-patterns/SKILL.md) | Khớp |
| [sql](../skills/database/dev-database/references/sql.md) | default | Viết lại | [github-awesome-copilot · sql-code-review](../upstream/github-awesome-copilot/skills/sql-code-review/SKILL.md) | Khớp |
| [impact](../skills/database/dev-database/references/impact.md) | support | Viết lại | [github-awesome-copilot · sql-object-impact-analysis](../upstream/github-awesome-copilot/skills/sql-object-impact-analysis/SKILL.md) | Khớp |
| [postgres-review](../skills/database/dev-database/references/postgres-review.md) | support | Viết lại | [github-awesome-copilot · postgresql-code-review](../upstream/github-awesome-copilot/skills/postgresql-code-review/SKILL.md) | Khớp |
| [postgres-plan](../skills/database/dev-database/references/postgres-plan.md) | support | Viết lại | [github-awesome-copilot · postgresql-optimization](../upstream/github-awesome-copilot/skills/postgresql-optimization/SKILL.md) | Khớp |
| [jpa](../skills/database/dev-database/references/jpa.md) | support | Viết lại | [github-awesome-copilot · java-hibernate-jpa](../upstream/github-awesome-copilot/skills/java-hibernate-jpa/SKILL.md) | Khớp |
