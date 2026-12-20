use serde::{Deserialize, Serialize};

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct CleanConfig {
    pub drop_nulls: bool,
    pub drop_duplicates: bool,
    pub fill_missing: Option<f64>,
    pub normalize: bool,
    pub strip_whitespace: bool,
}

impl Default for CleanConfig {
    fn default() -> Self {
        CleanConfig {
            drop_nulls: true,
            drop_duplicates: true,
            fill_missing: None,
            normalize: false,
            strip_whitespace: true,
        }
    }
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct CleanedRow {
    pub values: Vec<f64>,
    pub labels: Vec<String>,
}

pub fn clean_csv(input: &str, config: &CleanConfig) -> Result<String, String> {
    let mut rows: Vec<Vec<String>> = Vec::new();
    for line in input.lines() {
        if line.trim().is_empty() {
            continue;
        }
        let fields: Vec<String> = if config.strip_whitespace {
            line.split(',').map(|f| f.trim().to_string()).collect()
        } else {
            line.split(',').map(|f| f.to_string()).collect()
        };
        rows.push(fields);
    }
    if rows.is_empty() {
        return Ok(String::new());
    }
    if config.drop_duplicates {
        rows.dedup();
    }
    let mut cleaned: Vec<Vec<String>> = Vec::new();
    for row in &rows {
        if config.drop_nulls && row.iter().any(|f| f.is_empty()) {
            continue;
        }
        cleaned.push(row.clone());
    }
    let mut out = String::new();
    for (i, row) in cleaned.iter().enumerate() {
        if i > 0 {
            out.push('\n');
        }
        out.push_str(&row.join(","));
    }
    Ok(out)
}

pub fn clean_values(values: &[f64], config: &CleanConfig) -> Vec<f64> {
    let mut out: Vec<f64> = Vec::new();
    for &v in values {
        if v.is_nan() || !v.is_finite() {
            if let Some(fill) = config.fill_missing {
                out.push(fill);
            }
            continue;
        }
        out.push(v);
    }
    out
}