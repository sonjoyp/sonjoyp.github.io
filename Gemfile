source 'https://rubygems.org'

group :jekyll_plugins do
  gem 'jekyll', '~> 4.4.1'
  gem 'jekyll-feed'
  gem 'jekyll-sitemap'
  gem 'jekyll-redirect-from'
  gem 'jekyll-gist'
  gem 'jekyll-paginate'
  gem 'jemoji'
end

gem 'kramdown', '>= 2.5'
gem 'kramdown-parser-gfm'

# Windows has no zoneinfo files, so Jekyll needs tzinfo-data there to honor
# `timezone` in _config.yml (the build otherwise fails with
# TZInfo::DataSourceNotFound). Same block as `jekyll new`; ignored on Linux CI.
platforms :mingw, :x64_mingw, :mswin, :jruby do
  gem 'tzinfo-data'
end
