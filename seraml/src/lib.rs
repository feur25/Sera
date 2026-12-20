use pyo3::prelude::*;

#[pymodule]
fn seraml(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add("__version__", env!("CARGO_PKG_VERSION"))?;
    seraplot::bindings::commands::ml::register_full_ml(m.as_gil_ref())?;
    Ok(())
}
