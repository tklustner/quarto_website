-- The full figures are hidden until a reader opens one (build_charts.py): the browser fetches each image only then.
function Image(image)
  image.attributes.loading = "lazy"
  return image
end
