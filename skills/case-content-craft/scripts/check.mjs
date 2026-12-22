#!/usr/bin/env node
/** 案例内容检查入口（Host 机器检查）。 */
import { evaluateCaseContent } from '../../../checks/case-content-checker.mjs'

let raw = ''
for await (const part of process.stdin) {
  raw += part
  if (Buffer.byteLength(raw) > 40 * 1024 * 1024) throw new Error('input limit')
}
const input = JSON.parse(raw)
const allowed = ['case-content-structure', 'case-content-ledger-binding']
if (input.protocolVersion !== 1 || !Array.isArray(input.resultIds) ||
    input.resultIds.length !== allowed.length || !allowed.every(id => input.resultIds.includes(id))) {
  throw new Error('declared check/result mismatch')
}
process.stdout.write(JSON.stringify(evaluateCaseContent(input)))
