json_structure_obj ={
    "title":"Review" ,
  "type": "object",
  "properties": {
    "summary": {
      "type": "string",
      "description": "A concise summary of the overall product review."
    },
    "sentiment": {
      "type": "string",
      "enum": ["pos", "neg", "neut"],
      "description": "Overall product review sentiment: Positive, Negative, or Neutral."
    },
    "pros": {
      "type": "array",
      "items": {
        "type": "string"
      },
      "description": "List of positive product features and advantages."
    },
    "cons": {
      "type": "array",
      "items": {
        "type": "string"
      },
      "description": "List of negative product features and disadvantages."
    },
    "rating": {
      "type": "number",
      "exclusiveMinimum": -1,
      "exclusiveMaximum": 5.0,
      "description": "Overall product rating out of 5.0"
    },
    "name": {
      "type": ["string", "null"],
      "description": "Name of the person who wrote the product review"
    }
  },
  "required": [
    "summary",
    "sentiment",
    "pros",
    "cons",
    "rating"
  ]
}
