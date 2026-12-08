import { fileURLToPath } from 'node:url'

const slidesPath = fileURLToPath(new URL('./slides.md', import.meta.url))
const slideModule = /^\/slides\.md(__slidev_\d+\.(?:md|frontmatter)(?:\?.*)?)$/

export default {
  plugins: [
    {
      name: 'resolve-local-slide-modules',
      apply: 'serve',
      enforce: 'pre',
      resolveId: {
        order: 'pre',
        handler(id) {
          // Slidev's virtual modules need the source path to resolve relative imports.
          const modulePath = id.startsWith('/@fs/') ? id.slice(4) : id
          const localPath = modulePath.startsWith(slidesPath)
            ? `/slides.md${modulePath.slice(slidesPath.length)}`
            : modulePath
          const match = slideModule.exec(localPath)
          return match ? `${slidesPath}${match[1]}` : null
        },
      },
    },
  ],
}
