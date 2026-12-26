---
type: Agent Object
title: Edge gateway
resource: example://lab/gateway
agent_object:
  version: "0.2"
  id: gateway
---

The gateway represents the shared delivery path. It owns questions about
which route served a transfer, including when a measurement is missing.
It can compare payload bytes with relay observations without inspecting
individual workloads or their content.
