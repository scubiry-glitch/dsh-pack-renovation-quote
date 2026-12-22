/** 报价方案报告机器检查：章节结构、账本绑定与产物卫生。 */
import { runCheck, artifactBytes, readLedger, sectionsOrdered, htmlSanity, hash, result }
  from './renovation-check-lib.mjs'

const SECTIONS = ['结论先行', '产品与套餐价值', '物料清单', '付款方案对比', '服务承诺', '风险与待确认项', '口径与假设']
const ALLOWED = ['quote-proposal-structure', 'quote-proposal-ledger-binding']

export function evaluateQuoteProposal(input) {
  const mdBytes = artifactBytes(input, 'md', 2 * 1024 * 1024)
  const htmlBytes = artifactBytes(input, 'html', 2 * 1024 * 1024)
  const pdfBytes = artifactBytes(input, 'pdf', 20 * 1024 * 1024)
  const ledgerBytes = artifactBytes(input, 'evidence', 256 * 1024)
  const md = mdBytes.toString('utf8'), page = htmlBytes.toString('utf8')
  const ledger = readLedger(ledgerBytes, { requireHtml: true })
  const bound = typeof ledger.template === 'string' && ledger.template.length > 0 &&
    ledger.mdSha256 === hash(mdBytes) && ledger.htmlSha256 === hash(htmlBytes) &&
    ledger.pdfSha256 === hash(pdfBytes) && /^[a-f0-9]{64}$/.test(ledger.dataSha256)
  const structure = sectionsOrdered(page, SECTIONS) && sectionsOrdered(md, SECTIONS) &&
    page.includes('待确认项') && htmlSanity(page) && !/[〔〕]/.test(md)
  const numbersGate = /总价|月付/.test(page) && page.includes('口径与假设')
  return [
    result(ALLOWED[0], structure && numbersGate,
      structure && numbersGate ? 'sections ordered + caliber section present' : 'missing sections/order or caliber section'),
    result(ALLOWED[1], bound, bound ? 'ledger digests bind md/html/pdf/data' : 'ledger digest mismatch'),
  ]
}
