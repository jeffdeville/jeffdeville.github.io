source 'https://rubygems.org'

ruby '>= 2.7'

# Core site engine
gem 'jekyll', '~> 4.4.1'

# Markdown GFM support for kramdown v2
gem 'kramdown-parser-gfm'

# Plugins (the site's own layouts live in _layouts; no theme gem)
group :jekyll_plugins do
  gem 'jekyll-seo-tag'
  gem 'jekyll-sitemap'
  gem 'jekyll-feed'
end

group :development do
  # Ensure `jekyll serve` works smoothly on Ruby 3.x
  gem 'webrick'
end
