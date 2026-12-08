# Local preview only: lets `jekyll serve` play a video properly.
#
# A browser fetches a video in pieces. After the first piece it asks for the next with an If-Range header:
# "send me this range if the file is unchanged, otherwise send the whole file". WEBrick, the server behind
# `jekyll serve`, answers that with "304 Not Modified" and no data, so the video freezes after a second or so.
# This answers it the way the HTTP standard says to. The published site is served by GitHub Pages and never runs this.
begin
  require 'webrick'

  module WebrickIfRange
    def not_modified?(req, res, mtime, etag)
      if (asked = req['if-range'])
        bare = ->(v) { v.to_s.sub(/\AW\//, '').delete('"') }
        same = WEBrick::HTTPUtils.split_header_value(asked).any? { |v| bare.(v) == bare.(etag) } ||
               (Time.httpdate(asked) >= mtime rescue false)
        req.header.delete('range') unless same # changed since: send the whole file
        return false
      end
      super
    end
  end
  WEBrick::HTTPServlet::DefaultFileHandler.prepend(WebrickIfRange)
rescue LoadError
  # webrick is a development gem; a build without it has nothing to patch
end
