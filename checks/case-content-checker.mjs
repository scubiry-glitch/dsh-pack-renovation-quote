/** 案例内容 PDF 机器检查：章节结构、provenance 线索、账本绑定（md/pdf/evidence）。 */
import { runCheck, artifactBytes, readLedger, sectionsOrdered, hash, result }
  from './renovation-check-lib.mjs'

const SECTIONS = ['案例摘要', '标的与方案', '数据支撑', '客户旅程', '关键决策点', '数据来源清单']
const ALLOWED = ['case-content-structure', 'case-content-ledger-binding']

export function evaluateCaseContent(input) {
  const mdBytes = artifactBytes(input, 'md', 2 * 1024 * 1024)
  const pdfBytes = artifactBytes(input, 'pdf', 20 * 1024 * 1024)
  const ledgerBytes = artifactBytes(input, 'evidence', 256 * 1024)
  const md = mdBytes.toString('utf8')
  const ledger = readLedger(ledgerBytes, { requireHtml: false })
  const bound = typeof ledger.template === 'string' && ledger.template.length > 0 &&
    ledger.mdSha256 === hash(mdBytes) && ledger.pdfSha256 === hash(pdfBytes) &&
    /^[a-f0-9]{64}$/.test(ledger.dataSha256)
  const structure = sectionsOrdered(md, SECTIONS) && !/[〔〕]/.test(md)
  const provenanceGate = typeof ledger.sourceCount === 'number' && ledger.sourceCount > 0 &&
    /来源|provenance/.test(md) && /脱敏|占位/.test(md)
  return [
    result(ALLOWED[0], structure && provenanceGate,
      structure && provenanceGate ? 'sections ordered + 来源清单/脱敏说明 present'
        : 'missing sections/order or 来源/脱敏说明'),
    result(ALLOWED[1], bound, bound ? 'ledger digests bind md/pdf/data' : 'ledger digest mismatch'),
  ]
}
