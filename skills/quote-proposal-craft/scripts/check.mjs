#!/usr/bin/env node
/** 报价方案报告检查入口：Host 机器检查经此执行（结果 id 见 craft 声明）。 */
import { evaluateQuoteProposal } from '../../../checks/quote-proposal-checker.mjs'

let raw = ''
for await (const part of process.stdin) {
  raw += part
  if (Buffer.byteLength(raw) > 40 * 1024 * 1024) throw new Error('input limit')
}
const input = JSON.parse(raw)
const allowed = ['quote-proposal-structure', 'quote-proposal-ledger-binding']
if (input.protocolVersion !== 1 || !Array.isArray(input.resultIds) ||
    input.resultIds.length !== allowed.length || !allowed.every(id => input.resultIds.includes(id))) {
  throw new Error('declared check/result mismatch')
}
process.stdout.write(JSON.stringify(evaluateQuoteProposal(input)))
