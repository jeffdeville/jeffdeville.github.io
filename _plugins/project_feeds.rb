# frozen_string_literal: true

# Each project gets its own RSS feed of build-log stories.
# A post opts in with `project: <project-slug>`. jekyll-feed only builds tag feeds for
# tags made of letters, digits and underscores, so tag every such post with the slug in that
# form (redstone-academy -> redstone_academy). The project page links to
# /feed/by_tag/<feed_tag>.xml, where feed_tag is set below.
Jekyll::Hooks.register :site, :post_read do |site|
  site.posts.docs.each do |post|
    project = post.data["project"]
    next unless project

    tag = project.to_s.tr("-", "_")
    tags = Array(post.data["tags"])
    post.data["tags"] = tags.include?(tag) ? tags : tags + [tag]
  end

  site.collections["projects"]&.docs&.each do |doc|
    doc.data["feed_tag"] = doc.data["slug"].to_s.tr("-", "_")
  end
end
