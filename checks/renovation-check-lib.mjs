/** 装修报价领域包共用机器检查库：结构、账本绑定与产物卫生。
 * 机械检查只验证结构与一致性；事实与数字仍由独立评审负责。 */
import { createHash } from 'node:crypto'

export const hash = bytes => createHash('sha256').update(bytes).digest('hex')
export const record = value => value !== null && typeof value === 'object' && !Array.isArray(value)

/** 证据账本最小字段；缺任一字段视为绑定失败。 */
export const LEDGER_FIELDS = ['template', 'dataSha256', 'mdSha256', 'pdfSha256',
  'sourceCount', 'independentReview']

export function readLedger(bytes, { requireHtml = true } = {}) {
  const evidence = JSON.parse(bytes.toString('utf8'))
  if (!record(evidence)) throw new Error('evidence must be an object')
  const ledger = Object.hasOwn(evidence, 'ledger') ? evidence.ledger : evidence
  if (!record(ledger)) throw new Error('ledger must be an object')
  const fields = requireHtml ? [...LEDGER_FIELDS, 'htmlSha256'] : LEDGER_FIELDS
  for (const field of fields) {
    if (!Object.hasOwn(ledger, field)) throw new Error('ledger missing field ' + field)
  }
  // 顶层镜像字段与账本冲突即失败（对齐 zhijian-rent-pricing 检查器纪律）
  for (const field of fields) {
    if (Object.hasOwn(evidence, field) && evidence[field] !== ledger[field]) {
      throw new Error('conflicting ledger field ' + field)
    }
  }
  if (Object.hasOwn(evidence, 'outputs')) {
    if (!Array.isArray(evidence.outputs)) throw new Error('outputs must be an array')
    const expect = requireHtml ? ['md', 'html', 'pdf'] : ['md', 'pdf']
    for (const role of expect) {
      const rows = evidence.outputs.filter(row => record(row) && row.role === role)
      if (rows.length !== 1 || rows[0].sha256 !== ledger[role === 'md' ? 'mdSha256' : role === 'html' ? 'htmlSha256' : 'pdfSha256']) {
        throw new Error('conflicting output digest ' + role)
      }
    }
  }
  return ledger
}

export function artifactBytes(input, key, max) {
  const item = input.artifacts?.[key]
  if (!item || typeof item.content !== 'string') throw new Error('missing ' + key)
  const bytes = Buffer.from(item.content, item.encoding === 'base64' ? 'base64' : 'utf8')
  if (bytes.length > max || (item.sha256 && hash(bytes) !== item.sha256)) throw new Error('invalid ' + key + ' bytes')
  return bytes
}

/** 章节顺序：sections 为关键词数组，html/md 中按顺序出现且互不倒置。 */
export function sectionsOrdered(text, sections) {
  const positions = sections.map(section => text.indexOf(section))
  return positions.every((position, index) => position >= 0 && (index === 0 || position > positions[index - 1]))
}

/** HTML 产物卫生：单 h1、无脚本/外链资源、无全角括号残留。 */
export function htmlSanity(page) {
  return (page.match(/<h1\b/g) ?? []).length === 1 &&
    !/<(?:script|iframe|img)\b/i.test(page) &&
    !/\b(?:src|href)=["']https?:\/\//i.test(page) &&
    !/[〔〕]/.test(page)
}

export const result = (id, ok, detail) => ({ id, status: ok ? 'passed' : 'failed', detail })

/** 统一入口：runner 传入 {protocolVersion, resultIds, artifacts}，逐 resultId 返回结果。 */
export function runCheck(input, allowed, evaluate) {
  if (input.protocolVersion !== 1 || !Array.isArray(input.resultIds) ||
      input.resultIds.length !== allowed.length || !allowed.every(id => input.resultIds.includes(id))) {
    throw new Error('declared check/result mismatch')
  }
  return evaluate(input)
}
