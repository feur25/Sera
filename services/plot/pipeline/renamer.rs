use serde::{Deserialize, Serialize};

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct RenameRule {
    pub pattern: String,
    pub replacement: String,
    pub is_regex: bool,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct RenameConfig {
    pub rules: Vec<RenameRule>,
    pub prefix: Option<String>,
    pub suffix: Option<String>,
    pub lowercase: bool,
    pub uppercase: bool,
}

impl Default for RenameConfig {
    fn default() -> Self {
        RenameConfig {
            rules: Vec::new(),
            prefix: None,
            suffix: None,
            lowercase: false,
            uppercase: false,
        }
    }
}

pub fn rename_label(label: &str, config: &RenameConfig) -> String {
    let mut out = label.to_string();
    for rule in &config.rules {
        if rule.is_regex {
            if let Ok(re) = regex::Regex::new(&rule.pattern) {
                out = re.replace_all(&out, &rule.replacement).to_string();
            }
        } else {
            out = out.replace(&rule.pattern, &rule.replacement);
        }
    }
    if let Some(prefix) = &config.prefix {
        out = format!("{}{}", prefix, out);
    }
    if let Some(suffix) = &config.suffix {
        out = format!("{}{}", out, suffix);
    }
    if config.lowercase {
        out = out.to_lowercase();
    }
    if config.uppercase {
        out = out.to_uppercase();
    }
    out
}

pub fn rename_labels(labels: &[String], config: &RenameConfig) -> Vec<String> {
    labels.iter().map(|l| rename_label(l, config)).collect()
}