#!/usr/bin/env node
/** 资管投入回报测算报告检查入口（Host 机器检查）。 */
import { evaluateAssetManager } from '../../../checks/asset-manager-checker.mjs'

let raw = ''
for await (const part of process.stdin) {
  raw += part
  if (Buffer.byteLength(raw) > 40 * 1024 * 1024) throw new Error('input limit')
}
const input = JSON.parse(raw)
const allowed = ['asset-manager-structure', 'asset-manager-ledger-binding']
if (input.protocolVersion !== 1 || !Array.isArray(input.resultIds) ||
    input.resultIds.length !== allowed.length || !allowed.every(id => input.resultIds.includes(id))) {
  throw new Error('declared check/result mismatch')
}
process.stdout.write(JSON.stringify(evaluateAssetManager(input)))
