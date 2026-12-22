/** 资管投入回报测算报告机器检查：章节结构、三维度敏感性线索、账本绑定与产物卫生。 */
import { runCheck, artifactBytes, readLedger, sectionsOrdered, htmlSanity, hash, result }
  from './renovation-check-lib.mjs'

const SECTIONS = ['结论先行', '标的与假设', '租金行情对标', '三方案', '敏感性', '风险与限制', '证据清单']
const ALLOWED = ['asset-manager-structure', 'asset-manager-ledger-binding']

export function evaluateAssetManager(input) {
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
    htmlSanity(page) && !/[〔〕]/.test(md)
  const calcGate = typeof ledger.calculationStepCount === 'number' && ledger.calculationStepCount > 0 &&
    /回本/.test(page + md) && /挂牌|成交/.test(page + md)
  const sensitivity = /投入/.test(page + md) && /空置/.test(page + md) && (page + md).includes('工期')
  return [
    result(ALLOWED[0], structure && calcGate && sensitivity,
      structure && calcGate && sensitivity ? 'sections + 回本算式 + 敏感性三维度线索 present'
        : 'missing sections/order, 回本算式 or 敏感性三维度'),
    result(ALLOWED[1], bound, bound ? 'ledger digests bind md/html/pdf/data' : 'ledger digest mismatch'),
  ]
}
